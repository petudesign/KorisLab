"""Optional FIBA LiveStats reader for historical shot-feed experiments."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ingestion.http_json import get_json_object


FIBA_DATA_URL = "https://fibalivestats.dcd.shared.geniussports.com/data/{match_id}/data.json"


class FibaLiveStatsError(RuntimeError):
    """Raised when a FIBA LiveStats payload cannot be retrieved or decoded."""


@dataclass(frozen=True)
class FibaLiveStatsClient:
    timeout_seconds: float = 20.0

    def get_data(self, match_id: str) -> dict[str, Any]:
        url = FIBA_DATA_URL.format(match_id=match_id)
        return get_json_object(
            url,
            headers={"Accept": "application/json", "User-Agent": "KorisLab/0.1"},
            timeout=self.timeout_seconds,
            error=FibaLiveStatsError,
            label="FIBA LiveStats",
        )
