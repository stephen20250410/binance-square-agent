from __future__ import annotations

from .provenance import ProvenanceValue


def has_data(value: ProvenanceValue | dict) -> bool:
    if isinstance(value, ProvenanceValue):
        return not value.is_missing()
    return value.get("source_type") != "data_missing" and value.get("normalized_value") != "data_missing"


ALTCOIN_RULES = [
    "Use only fields present in the context pack.",
    "If a field is missing, skip that sentence or section; do not explain the missing data.",
    "Altcoin posts may discuss tokenomics, unlocks, holder concentration, funding, open interest, DEX liquidity, whale actions, and smart money only when those fields have valid provenance.",
    "Every trade post must state a directional bias.",
    "Risk disclaimer should be one sentence: 仅代表个人观点，不构成投资建议。",
]


MAINSTREAM_RULES = [
    "BTC and ETH posts should focus on macro, news, ETF/fund flow, US market linkage, risk sentiment, technical levels, and direction.",
    "Do not use altcoin-specific metrics such as FDV, unlocks, holder concentration, project intro, or top holder ratios.",
    "Avoid newswire tone; turn news into a market judgment.",
    "Every mainstream post must state a directional bias.",
    "Risk disclaimer should be one sentence: 仅代表个人观点，不构成投资建议。",
]
