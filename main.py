#!/usr/bin/env python3
"""The night patrol files its 3 A.M. incident report by text."""

import os
from pathlib import Path

# Three observations from the patrol, in escalating order of concern:
# an appliance, a plant, and finally the human's own foot.
PATROL_LOG = (
    "fridge hummed",
    "plant survived",
    "your foot twitched",
)

# The response taken, and the sign-off of a cat that considers
# the matter closed.
RESPONSE = "i bit it out of caution"
SIGN_OFF = "sleep tight"


def compose_report() -> str:
    observations = ", ".join(PATROL_LOG)
    return f"3am report: {observations}. {RESPONSE}. {SIGN_OFF}"


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    return line


def entry_text() -> str:
    """Compose then validate, so main() only handles the file write."""
    return validate(compose_report())


def main() -> None:
    line = entry_text()
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
