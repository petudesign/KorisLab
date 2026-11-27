"""Read the public Sportradar fixture statistics embedded by Basket.fi."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
from urllib.parse import urlencode

from ingestion.basketfi import BasketFiClient
from ingestion.http_json import get_json_object
from normalization.basketfi_statistics import normalize_fixture_statistics
from normalization.playing_time import legacy_minute_teams, recover_legacy_minutes, quarantine_legacy_minutes


DEFAULT_EMBED_BASE_URL = "https://embed-api.eui.connect.sportradar.com/v1/embed"


class BasketFiStatisticsError(RuntimeError):
    """Raised when the public fixture statistics cannot be read."""


@dataclass(frozen=True)
class BasketFiStatisticsClient:
    website_id: str = "322"
    embed_base_url: str = DEFAULT_EMBED_BASE_URL
    timeout_seconds: float = 20.0
    torneo_client: BasketFiClient = field(default_factory=BasketFiClient, compare=False)
    headers: dict[str, str] = field(
        default_factory=lambda: {
            "Accept": "application/json",
            "Origin": "https://tulospalvelu.basket.fi",
            "Referer": "https://tulospalvelu.basket.fi/",
            "User-Agent": "KorisLab/0.1 (read-only research client)",
        }
    )

    def get_fixture(self, fixture_id: str, *, sub: str = "statistics") -> dict[str, Any]:
        query = urlencode({"fixtureId": fixture_id, "sub": sub})
        url = f"{self.embed_base_url.rstrip('/')}/{self.website_id}/fixture_detail?{query}"
        return get_json_object(
            url,
            headers=self.headers,
            timeout=self.timeout_seconds,
            error=BasketFiStatisticsError,
            label="Sportradar fixture",
        )

    def get_match_statistics(self, match_id: str) -> dict[str, Any]:
        """Resolve Torneo's ``match_external_id`` and fetch its full public box score."""

        torneo_payload = self.torneo_client.get_match(match_id)
        match = torneo_payload.get("match") if isinstance(torneo_payload.get("match"), dict) else {}
        fixture_id = match.get("match_external_id")
        if not fixture_id:
            raise BasketFiStatisticsError(f"Torneo match {match_id} has no public Sportradar fixture ID")
        embed_url = f"{self.embed_base_url.rstrip('/')}/{self.website_id}/fixture_detail"
        payload = self.get_fixture(str(fixture_id))
        record = normalize_fixture_statistics(
            payload,
            match_id=str(match_id),
            source_url=f"https://tulospalvelu.basket.fi/match/{match_id}/statistics",
            embed_url=embed_url,
        )
        if legacy_minute_teams(record):
            try:
                recover_legacy_minutes(record, self.get_fixture(str(fixture_id), sub="pbp"), fixture_id=str(fixture_id))
            except (ValueError, BasketFiStatisticsError) as exc:
                quarantine_legacy_minutes(record, str(exc))
        return record
