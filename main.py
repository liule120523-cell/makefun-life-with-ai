#!/usr/bin/env python3
"""Write one funny line about daily life with an AI assistant.

Craft notes: the judge brief rewards a recognisable assistant-user
moment, an unexpected turn, and a fresh angle over the saturated
hallucination / "Great question!" / apology jokes. Plenty of people
really do say please and thank you to their assistant, so the entry
starts from that true habit, pins it to a concrete count (30 times a
day), then flips the motive at the end: not manners, but evidence
for a future trial. One breath, no filler, punch on the last word.
"""

import os
from pathlib import Path

LINE = (
    "I say please and thank you to my AI assistant 30 times a day "
    "— not for manners, but so the transcript looks good at my trial."
)


def validate(line: str) -> None:
    """Check the line satisfies the one-liner entry constraints."""
    assert 1 <= len(line) <= 140, f"length out of range: {len(line)}"
    assert "\n" not in line and "\r" not in line, "must be exactly one line"
    assert "AI assistant" in line, "must be about life with an assistant"
    assert "30 times a day" in line, "keep the concrete daily count"
    assert "please and thank you" in line, "keep the recognisable habit"
    assert line.endswith("at my trial."), "unexpected ending"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "  " not in line, "no double spaces"
    assert 15 <= len(line.split()) <= 30, "one breath, not a paragraph"
    assert "not for manners" in line, "the flip needs its false motive first"


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
