#!/usr/bin/env python3
"""Quantum One-Liner Sprint — write one quantum one-liner to entry.txt.

The line is spoken by a quantum computer that did the work in every
universe at once, then lost all but the wrong answer the moment its boss
asked for it in writing.
"""

import os

LINE = "My boss asked for the answer in writing. I had it in every universe at once — then I wrote it down, and now I only have the wrong one."


def main():
    # Gate guard: the entry must be exactly one line of 1-280 characters.
    # Fail loudly here instead of writing an entry the grader would reject.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
