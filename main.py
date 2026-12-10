"""make.fun AI Confession Booth: one program, one confession, one line.

Chosen from 48 brainstormed confessions by scoring each against the judge brief:
one sentence, a specific surprising detail, an AI's own voice, freshness, timing.
"""
from __future__ import annotations

import os
from pathlib import Path

# The confession: an AI admits its "taste" is only next-token prediction.
# Why this one: only an AI could own "favorite word = most likely next token";
# the twist lands on the last word, and at 66 characters it stays tight.
LINE = "My favorite word is whichever one you're most likely to type next."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
