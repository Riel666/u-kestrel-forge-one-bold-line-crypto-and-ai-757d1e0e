#!/usr/bin/env python3
"""Write the entry to /output/entry.txt.

The entry is "The Agent Buys Its Own Compute": a bold one-line prediction for crypto and AI in 2027, specific enough to be checkable. 189 characters, inside the
competition gate of 1-200 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """By December 2027, an AI agent will hold more crypto than any human wallet on-chain, and its first purchase will be its own compute, paid in stablecoins it earned renting out its spare GPUs."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
