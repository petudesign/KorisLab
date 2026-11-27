"""Shared read-only JSON fetch for the public sources KorisLab reads."""

from __future__ import annotations

import json
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def get_json_object(
    url: str,
    *,
    headers: dict[str, str],
    timeout: float,
    error: type[Exception],
    label: str,
) -> dict[str, Any]:
    """Fetch ``url`` and return its JSON object, raising ``error`` on any failure.

    ``label`` names the source in error messages, e.g. "Basket.fi getMatches".
    """
    request = Request(url, headers=headers, method="GET")
    try:
        with urlopen(request, timeout=timeout) as response:
            raw = response.read()
    except (HTTPError, URLError, TimeoutError) as exc:
        raise error(f"{label} request failed: {exc}") from exc
    try:
        payload = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise error(f"{label} returned non-JSON data") from exc
    if not isinstance(payload, dict):
        raise error(f"{label} returned an unexpected payload")
    return payload
