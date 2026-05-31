from __future__ import annotations

import argparse
import json
from pathlib import Path

from .validator import validate_batch


SAMPLE_POSTS = [
    {
        "id": "sample_altcoin_style_a",
        "symbol": "NEARUSDT",
        "content_type": "altcoin_trade_post",
        "style_assigned": "Style A",
        "direction": "long",
        "hook": "NEAR 今天进入涨幅榜前列，价格强度和成交量同时抬升，短线更像是资金在抢先试盘。",
        "body": "NEAR 属于高性能 L1/AI 生态方向，今天 24 小时涨幅进入市场前排。现货成交放大，价格站上短线均线后，右侧资金更愿意接力。策略上我偏向等回踩不破关键支撑再做多，追高性价比一般。仅代表个人观点，不构成投资建议。",
    },
    {
        "id": "sample_altcoin_style_b",
        "symbol": "ONDOUSDT",
        "content_type": "altcoin_trade_post",
        "style_assigned": "Style B",
        "direction": "long",
        "hook": "ONDO 的看点不只是涨幅，而是 RWA 叙事还在，且价格短线没有明显破位。",
        "body": "ONDO 属于 RWA 赛道，今天涨幅靠前。当前价格仍在短线支撑上方，成交量没有明显塌陷，说明这轮反弹还没有完全失去承接。我的判断是震荡偏多，适合等回踩确认，不适合无脑追。仅代表个人观点，不构成投资建议。",
    },
    {
        "id": "sample_btc",
        "symbol": "BTCUSDT",
        "content_type": "mainstream_trade_post",
        "direction": "long",
        "hook": "BTC 今天不是单纯被消息拉了一下，而是宏观风险偏好回暖后，价格重新站回短线关键位。",
        "body": "地缘政治缓和会降低市场避险情绪，纳指维持强势，美元指数没有继续上冲，这对 BTC 是偏多组合。恐惧贪婪指数仍低，说明市场还没真正一致看多，反而给反弹留下空间。我的方向是震荡偏多，回踩关键支撑不破可以考虑多头思路。仅代表个人观点，不构成投资建议。",
    },
    {
        "id": "sample_knowledge",
        "symbol": "BTCUSDT",
        "content_type": "knowledge_article",
        "direction": "none",
        "hook": "资金费率不是多空人数投票，它只是持仓成本。",
        "body": "很多新手看到正资金费率就以为一定要涨，这是误区。资金费率为正，只能说明做多的人在付成本，不等于多头一定赢。真正要一起看的，是未平仓合约量和价格位置。价格上涨、未平仓合约量放大，说明新增资金在进场；价格不涨、未平仓合约量下降，说明资金可能在撤。记住一句话：费率看成本，未平仓合约量看参与度。",
    },
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="examples/generated_sample.json")
    args = parser.parse_args()

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "posts": SAMPLE_POSTS,
        "validation": validate_batch(SAMPLE_POSTS),
    }
    output.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"wrote {output}")


if __name__ == "__main__":
    main()
