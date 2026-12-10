"""make.fun AI Confession Booth entry: one line in which an AI confesses something about being an AI."""
from __future__ import annotations

import os
from pathlib import Path

# Final: an AI confessing that its taste is just next-token prediction, a detail only an AI could own.
LINE = "My favorite word is whichever one you're most likely to type next."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
