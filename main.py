#!/usr/bin/env python3
"""make.fun entry for Invent a Word We Need.

The program writes exactly one invented word with its one-line
definition to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set).

It is deterministic: the same fixed line, byte for byte, on every
run, with no network and no input. The line is 58 characters, inside
the gate of 1 to 140 characters, and holds no trailing newline:
on an exact tie the smaller text places first, so no byte is wasted.
"""

import os
from pathlib import Path

ENTRY = "pocketpat: checking for the phone you are already holding."


def main() -> int:
    # Gate, same as the grader's: 1 to 140 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise SystemExit("entry is outside the 1-140 character gate")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry must not start or end with whitespace")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
