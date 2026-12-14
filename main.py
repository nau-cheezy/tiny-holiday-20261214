#!/usr/bin/env python3
"""Emit the one-line entry for the tiny-holiday bounty.

Reads entry.txt beside this script, checks it is a single line of at
most 140 characters, writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it. Standard library only; no
network, no randomness, so every run emits identical bytes.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 140


def main() -> int:
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8")
    # Accept exactly one line, optionally closed by a single newline.
    # Checking the raw text (instead of a stripped copy) also rejects
    # blank lines hiding at the start or end of the file.
    line = text[:-1] if text.endswith("\n") else text
    if not line or line != line.strip() or "\n" in line or "\r" in line:
        print("entry.txt must contain exactly one line", file=sys.stderr)
        return 1
    # Fail loudly with both counts: a silent truncation here would
    # change the judged text instead of surfacing the problem.
    if len(line) > MAX_CHARS:
        print(
            f"entry has {len(line)} characters, limit is {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
