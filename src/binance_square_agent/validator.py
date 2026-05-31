from __future__ import annotations

from collections import Counter
from typing import Any


ALTCOIN_ONLY_TERMS = ["完全稀释估值", "FDV", "代币解锁", "持币集中度", "前十大持币"]
MISSING_DATA_FILLER = ["数据缺失", "研究数据不足", "建议以观察为主", "暂无法精确"]


def validate_post(post: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    body = f"{post.get('hook', '')}\n{post.get('body', '')}"
    content_type = post.get("content_type")

    if content_type == "mainstream_trade_post":
        leaked = [term for term in ALTCOIN_ONLY_TERMS if term in body]
        if leaked:
            errors.append(f"mainstream post contains altcoin-only terms: {', '.join(leaked)}")

    filler = [term for term in MISSING_DATA_FILLER if term in body]
    if filler:
        errors.append(f"post uses missing-data filler text: {', '.join(filler)}")

    if content_type in {"altcoin_trade_post", "mainstream_trade_post"} and not post.get("direction"):
        errors.append("trade post has no directional bias")

    return errors


def validate_batch(posts: list[dict[str, Any]]) -> dict[str, Any]:
    item_results = []
    for post in posts:
        errors = validate_post(post)
        item_results.append(
            {
                "id": post.get("id"),
                "status": "fail" if errors else "pass",
                "errors": errors,
            }
        )

    altcoins = [p for p in posts if p.get("content_type") == "altcoin_trade_post"]
    style_counts = Counter(p.get("style_assigned") for p in altcoins)
    symbol_counts = Counter(p.get("symbol") for p in altcoins)

    batch_errors = []
    if altcoins and style_counts.get("Style A", 0) != style_counts.get("Style B", 0):
        batch_errors.append(f"altcoin style imbalance: {dict(style_counts)}")

    duplicates = {symbol: count for symbol, count in symbol_counts.items() if count > 1}
    if duplicates:
        batch_errors.append(f"duplicate altcoin symbols: {duplicates}")

    failed_items = [item for item in item_results if item["status"] == "fail"]
    return {
        "overall_status": "fail" if failed_items or batch_errors else "pass",
        "item_results": item_results,
        "batch_errors": batch_errors,
    }
