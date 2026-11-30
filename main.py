#!/usr/bin/env python3
"""The Friday Afternoon Alibi — one-line excuse, stdlib only.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, 1-160 chars).
"""
import os

LINE = "I deleted the production database at 4:57 PM. The backup is intact \u2014 restoring it is scheduled for Monday, and so is my performance review."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    if not (1 <= len(LINE) <= 160):
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-160")
    if not LINE.strip():
        raise SystemExit("line is blank")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            raise SystemExit("read-back mismatch")


if __name__ == "__main__":
    main()
