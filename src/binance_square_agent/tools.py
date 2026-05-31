from __future__ import annotations

import json
import urllib.parse
import urllib.request
from typing import Any

from .provenance import ProvenanceValue


def fetch_json(url: str, timeout: int = 10) -> tuple[Any | None, str | None]:
    request = urllib.request.Request(url, headers={"User-Agent": "binance-square-agent/0.1"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8")), None
    except Exception as exc:  # pragma: no cover - network behavior varies by region
        return None, str(exc)


def binance_spot_ticker(symbol: str) -> dict[str, ProvenanceValue]:
    url = "https://data-api.binance.vision/api/v3/ticker/24hr"
    data, error = fetch_json(f"{url}?symbol={urllib.parse.quote(symbol)}")
    if not data:
        return {
            "price_change_24h_pct": ProvenanceValue.missing(f"Binance spot ticker failed: {error}"),
            "quote_volume_24h": ProvenanceValue.missing(f"Binance spot ticker failed: {error}"),
        }
    return {
        "price_change_24h_pct": ProvenanceValue.from_source(
            source_name="Binance Spot Ticker",
            source_url=url,
            source_type="official_api",
            confidence="high",
            raw_value=data.get("priceChangePercent"),
            normalized_value=float(data["priceChangePercent"]),
        ),
        "quote_volume_24h": ProvenanceValue.from_source(
            source_name="Binance Spot Ticker",
            source_url=url,
            source_type="official_api",
            confidence="high",
            raw_value=data.get("quoteVolume"),
            normalized_value=float(data["quoteVolume"]),
        ),
    }


def binance_futures_derivatives(symbol: str) -> dict[str, ProvenanceValue]:
    funding_url = "https://fapi.binance.com/fapi/v1/premiumIndex"
    oi_url = "https://fapi.binance.com/fapi/v1/openInterest"

    funding_data, funding_error = fetch_json(f"{funding_url}?symbol={urllib.parse.quote(symbol)}")
    oi_data, oi_error = fetch_json(f"{oi_url}?symbol={urllib.parse.quote(symbol)}")

    funding = ProvenanceValue.missing(f"funding unavailable: {funding_error}")
    if funding_data and funding_data.get("lastFundingRate") is not None:
        funding = ProvenanceValue.from_source(
            source_name="Binance Futures Premium Index",
            source_url=funding_url,
            source_type="official_api",
            confidence="high",
            raw_value=funding_data.get("lastFundingRate"),
            normalized_value=float(funding_data["lastFundingRate"]),
        )

    open_interest = ProvenanceValue.missing(f"open interest unavailable: {oi_error}")
    if oi_data and oi_data.get("openInterest") is not None:
        open_interest = ProvenanceValue.from_source(
            source_name="Binance Futures Open Interest",
            source_url=oi_url,
            source_type="official_api",
            confidence="high",
            raw_value=oi_data.get("openInterest"),
            normalized_value=float(oi_data["openInterest"]),
        )

    return {
        "funding_rate": funding,
        "open_interest": open_interest,
        "open_interest_change_72h": ProvenanceValue.missing("not implemented in public skeleton"),
    }


def dexscreener_pair_summary(symbol: str) -> dict[str, ProvenanceValue]:
    base = symbol.replace("USDT", "")
    url = f"https://api.dexscreener.com/latest/dex/search?q={urllib.parse.quote(base)}"
    data, error = fetch_json(url)
    pairs = data.get("pairs", []) if isinstance(data, dict) else []
    if not pairs:
        return {
            "liquidity_usd": ProvenanceValue.missing(f"DEX Screener unavailable: {error}"),
            "volume_24h_usd": ProvenanceValue.missing(f"DEX Screener unavailable: {error}"),
        }

    best_pair = pairs[0]
    return {
        "liquidity_usd": ProvenanceValue.from_source(
            source_name="DEX Screener",
            source_url=url,
            source_type="public_api",
            confidence="medium",
            raw_value=best_pair.get("liquidity", {}).get("usd"),
            normalized_value=best_pair.get("liquidity", {}).get("usd"),
        ),
        "volume_24h_usd": ProvenanceValue.from_source(
            source_name="DEX Screener",
            source_url=url,
            source_type="public_api",
            confidence="medium",
            raw_value=best_pair.get("volume", {}).get("h24"),
            normalized_value=best_pair.get("volume", {}).get("h24"),
        ),
    }
