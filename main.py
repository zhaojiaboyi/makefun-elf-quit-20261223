#!/usr/bin/env python3
"""Elf resignation note entry: writes one line to entry.txt."""
import os
from pathlib import Path

LINE = (
    "Dear Santa, I quit: 400 years of overtime, no dental, and you still "
    "call my hand-carved reindeer 'the cheap ones' — my tiny hat is on "
    "the bench, good luck with the list."
)


def main() -> int:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
