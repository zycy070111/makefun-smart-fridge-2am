#!/usr/bin/env python3
"""Writes one smart-fridge group-chat message to entry.txt.

Exactly one sentence, family-friendly: the fridge reports the fourth
2 AM door-opening to the family group chat, and the leftover cake
has had enough.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Family update: this is the fourth 2 AM door-opening tonight, "
    "and the leftover cake has officially filed for a restraining order."
)
MAX_CHARS = 140


def validate(line: str) -> str:
    """Self-checks: single line, within limit, exactly one sentence."""
    assert line == line.strip(), "entry must not have padding"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, limit {MAX_CHARS}"
    # Exactly one sentence: one terminal period, no other sentence enders.
    assert line.endswith(".") and line.count(".") == 1, "entry must be one sentence"
    assert "!" not in line and "?" not in line, "entry must be one sentence"
    return line


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    target = out_dir / "entry.txt"
    target.write_text(validate(LINE) + "\n", encoding="utf-8")
    # Read back so a partial or mangled write fails loudly, not silently.
    assert target.read_text(encoding="utf-8") == LINE + "\n", "entry.txt mismatch"
    print(f"Wrote {len(LINE)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
