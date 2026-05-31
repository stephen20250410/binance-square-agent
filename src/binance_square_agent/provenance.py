from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any


@dataclass(frozen=True)
class ProvenanceValue:
    source_name: str
    source_url: str
    source_type: str
    confidence: str
    raw_value: Any
    normalized_value: Any
    fetched_at: str

    @classmethod
    def from_source(
        cls,
        *,
        source_name: str,
        source_url: str,
        source_type: str,
        confidence: str,
        raw_value: Any,
        normalized_value: Any,
    ) -> "ProvenanceValue":
        return cls(
            source_name=source_name,
            source_url=source_url,
            source_type=source_type,
            confidence=confidence,
            raw_value=raw_value,
            normalized_value=normalized_value,
            fetched_at=datetime.now(timezone.utc).isoformat(),
        )

    @classmethod
    def missing(cls, reason: str = "not available") -> "ProvenanceValue":
        return cls.from_source(
            source_name="data_missing",
            source_url="data_missing",
            source_type="data_missing",
            confidence="none",
            raw_value=f"data_missing: {reason}",
            normalized_value="data_missing",
        )

    def is_missing(self) -> bool:
        return self.source_type == "data_missing" or self.normalized_value == "data_missing"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def value_or_none(value: ProvenanceValue) -> Any | None:
    if value.is_missing():
        return None
    return value.normalized_value
