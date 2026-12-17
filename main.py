#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — make.fun entry.

Writes a single line of at most 120 characters: the funniest message
a grandma would send, in her own voice.
"""

import os
from pathlib import Path

LINE = (
    "Sweetie, I finally learned emojis, so now I can be disappointed "
    "in you in color. Dinner Sunday. Love, Grandma"
)


def main() -> None:
    assert len(LINE) <= 120, f"line is {len(LINE)} characters, cap is 120"
    assert "\n" not in LINE, "entry must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
