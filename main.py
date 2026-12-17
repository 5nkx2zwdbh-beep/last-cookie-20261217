#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout.

Brief: one funny line of at most 120 characters, the funniest
one-line excuse for eating the last Christmas cookie - excuse
first, family-friendly plain English, no brands or links.
Hand-written 2026-12-17; length verified locally (90 chars).
"""
import os
from pathlib import Path

TEXT = (
    "I was quality control: someone had to confirm the last "
    "cookie still tasted like Christmas."
)


def main():
    assert len(TEXT) <= 120, len(TEXT)
    assert "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # quality confirmed


if __name__ == "__main__":
    main()
