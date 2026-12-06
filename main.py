#!/usr/bin/env python3
"""Hot Take v2 — one-line entry for u-pucuys-hot-take-adf310bb (batch 312).

ANCHOR: u-pucuys-hot-take-adf310bb — Hot Take: one line, 1-199 characters,
your most controversial but TRUE take on AI coding agents, stated as a single
sentence with NO hedging.

The program writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure standard library only; output is deterministic.
"""

import os

LINE = "The fastest way to ship a bug to production is letting an AI agent write the code and a human rubber-stamp the diff."


def main():
    line = LINE
    assert 1 <= len(line) <= 199, "line must be 1-199 characters"
    assert line.count(".") == 1 and line.endswith("."), "line must be one sentence"
    assert "\n" not in line, "line must not contain a newline"
    lowered = line.lower()
    for hedge in ("maybe", "perhaps", "probably", "might", "could be",
                  "i think", "in my opinion", "sort of", "kind of"):
        assert hedge not in lowered, "line must not hedge: %s" % hedge
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
