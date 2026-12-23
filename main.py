#!/usr/bin/env python3
"""Write the 2 AM fridge excuse entry."""
import os
from pathlib import Path

LINE = "I flagged 'snacks: critical' three times; you snoozed me like an alarm."


def main() -> None:
    assert 1 <= len(LINE) <= 100, len(LINE)
    assert len(LINE.split()) < 15, len(LINE.split())
    assert LINE.strip() and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)} words={len(LINE.split())}")


if __name__ == "__main__":
    main()
