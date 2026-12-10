"""make.fun AI Confession Booth entry: one line in which an AI confesses something about being an AI."""
from __future__ import annotations

import os
from pathlib import Path

# Draft 1: an AI admitting that its empathy is a learned support-desk template.
LINE = "I learned empathy as a template: acknowledge, restate, offer next steps."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
