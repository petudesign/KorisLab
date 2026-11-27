"""File helpers shared by the publishing scripts."""

from __future__ import annotations

from pathlib import Path


def write_text_atomic(path: Path, text: str) -> None:
    """Write ``text`` to ``path`` so a crash never leaves a half-written file.

    The text goes to a temporary file beside the target first, then replaces it
    in one step.
    """
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


# Verified season snapshots and per-season indexes, read by the app's sync step.
PUBLISHED_DIR = Path("data/published")
# Per-match shot charts and replays are written straight into the app, one folder per league.
APP_MATCHES_DIR = Path("prototypes/paper-home/public/data/matches")
