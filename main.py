#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes one line defending peanut butter and pickles on toast to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

LINE = "Peanut butter and pickles on toast: the crunch cuts through the richness, the salt wakes the peanut butter up, and grandma called it lunch, not a dare."


def main() -> int:
    if not 1 <= len(LINE) <= 199:
        print(f"line is {len(LINE)} chars, outside the 1-199 gate", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("line must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
