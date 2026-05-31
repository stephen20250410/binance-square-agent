from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .provenance import ProvenanceValue


@dataclass
class AltcoinContextPack:
    symbol: str
    ranking_side: str
    ranking_rank: int
    price_change_24h_pct: ProvenanceValue
    quote_volume_24h: ProvenanceValue
    project_identity: dict[str, ProvenanceValue]
    tokenomics: dict[str, ProvenanceValue]
    derivatives: dict[str, ProvenanceValue]
    dex_liquidity: dict[str, ProvenanceValue]
    onchain: dict[str, ProvenanceValue]
    strategy: dict[str, ProvenanceValue]

    def to_dict(self) -> dict[str, Any]:
        return {
            "symbol": self.symbol,
            "content_type": "altcoin_trade_post",
            "ranking": {
                "ranking_side": self.ranking_side,
                "ranking_rank": self.ranking_rank,
                "price_change_24h_pct": self.price_change_24h_pct.to_dict(),
                "quote_volume_24h": self.quote_volume_24h.to_dict(),
            },
            "project_identity": {k: v.to_dict() for k, v in self.project_identity.items()},
            "tokenomics": {k: v.to_dict() for k, v in self.tokenomics.items()},
            "derivatives": {k: v.to_dict() for k, v in self.derivatives.items()},
            "dex_liquidity": {k: v.to_dict() for k, v in self.dex_liquidity.items()},
            "onchain": {k: v.to_dict() for k, v in self.onchain.items()},
            "strategy": {k: v.to_dict() for k, v in self.strategy.items()},
        }


@dataclass
class MainstreamContextPack:
    symbol: str
    macro: dict[str, ProvenanceValue]
    technicals: dict[str, ProvenanceValue]
    strategy: dict[str, ProvenanceValue]

    def to_dict(self) -> dict[str, Any]:
        return {
            "symbol": self.symbol,
            "content_type": "mainstream_trade_post",
            "macro": {k: v.to_dict() for k, v in self.macro.items()},
            "technicals": {k: v.to_dict() for k, v in self.technicals.items()},
            "strategy": {k: v.to_dict() for k, v in self.strategy.items()},
        }
