#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes exactly one funny sentence to /output/entry.txt: the studio's
excuse for delaying its biggest game yet again.
"""

import os
import re
import sys

LINE = (
    "We are delaying our biggest game again because the dragon ate the "
    "release date, and our lawyers say that counts as legally binding."
)


def check_line(line: str) -> None:
    """Self-check: UTF-8 encodable, 1-200 chars, exactly one sentence."""
    if not line or line.strip() == "":
        raise SystemExit("entry must not be empty or whitespace-only")
    encoded = line.encode("utf-8")  # raises if not valid UTF-8 text
    if len(line) > 200:
        raise SystemExit(f"entry too long: {len(line)} characters (max 200)")
    if line != line.strip():
        raise SystemExit("entry must not start or end with whitespace")
    # Exactly one sentence: one terminal period, no other sentence ends.
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", line.strip()) if s]
    if len(sentences) != 1:
        raise SystemExit(f"entry must be exactly one sentence, got {len(sentences)}")
    if not line.rstrip().endswith("."):
        raise SystemExit("entry must end with a full stop")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line (no newline characters)")
    return encoded


def main() -> None:
    check_line(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # no trailing newline
    # Read-back guard: what landed on disk must be exactly the checked line.
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != LINE.encode("utf-8"):
        raise SystemExit("read-back mismatch: entry.txt differs from checked line")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
