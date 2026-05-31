from binance_square_agent.validator import validate_batch, validate_post


def test_mainstream_rejects_altcoin_terms():
    post = {
        "content_type": "mainstream_trade_post",
        "direction": "long",
        "body": "BTC 的完全稀释估值值得关注。",
    }
    assert validate_post(post)


def test_missing_data_filler_is_rejected():
    post = {
        "content_type": "altcoin_trade_post",
        "direction": "long",
        "body": "研究数据不足，建议以观察为主。",
    }
    assert validate_post(post)


def test_altcoin_style_balance_and_unique_symbols_pass():
    posts = [
        {"id": "a", "symbol": "AAAUSDT", "content_type": "altcoin_trade_post", "style_assigned": "Style A", "direction": "long", "body": "ok"},
        {"id": "b", "symbol": "BBBUSDT", "content_type": "altcoin_trade_post", "style_assigned": "Style B", "direction": "short", "body": "ok"},
    ]
    assert validate_batch(posts)["overall_status"] == "pass"
