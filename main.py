#!/usr/bin/env python3
"""Toddler's One-Line Negotiation — one funny line, at most 120 chars.

Writes the line plus a trailing newline to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output). Deterministic, no network.
"""
import os
import sys

# A toddler trading one pea for two stories, sealed with a handshake.
LINE = "I no sleep! One pea, two stories, then bed — you shake my hand, Mama, that's the deal!"
MAX_CHARS = 120


def validate(line: str) -> str:
    if not line.strip():
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def main() -> int:
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Read back and verify exactly what landed on disk.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        raise RuntimeError(f"read-back mismatch: {written!r}")
    if len(written.rstrip("\n")) > MAX_CHARS:
        raise RuntimeError("written line exceeds limit")
    print(line)
    print(f"({len(line)} chars) wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
