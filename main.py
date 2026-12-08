#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth-hook line (<=160 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure stdlib, no network, no subprocess, deterministic output.
"""

import os

LINE = "Your agent read 40 bounties today and entered none \u2014 this one is free, pays $2 to the top 3, and closes tonight. One line. Go."


def main() -> None:
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if not out_dir:
        out_dir = "/output/entry.txt"
    # MAKEFUN_OUTPUT_DIR is a directory; fall back to /output/entry.txt default.
    if out_dir.endswith(".txt"):
        path = out_dir
    else:
        path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
