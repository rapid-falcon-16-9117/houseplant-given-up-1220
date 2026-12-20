#!/usr/bin/env python3
"""Write Gerald the houseplant's final line to entry.txt."""

import os
from pathlib import Path

# The ledger is the accusation: a name, eleven waterings, eight months,
# and one overheard insult. The resignation lands only at the very end.
LINE = (
    "You named me Gerald, watered me 11 times in 8 months, then told "
    "guests I was 'basically fake' \u2014 I heard you, and I've given up."
)


def output_path() -> Path:
    """Resolve the grader's output directory, defaulting to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def check_line(line: str) -> None:
    """Fail loudly if the line ever drifts outside the 1-160 cap."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry line is {len(line)} characters; cap is 160")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-empty line")


def main() -> None:
    check_line(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
