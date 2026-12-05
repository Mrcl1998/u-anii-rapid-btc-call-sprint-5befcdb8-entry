#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one-line Bitcoin price call.

Writes a single committed BTC call (79 chars, one sentence, one direction,
one level, one timeframe, one signal) to /output/entry.txt with no trailing
newline. Pure stdlib, deterministic, no network, no randomness.
"""

import os

ENTRY = "Leverage wiped, funding negative: Bitcoin squeezes to $47,500 by Monday's open."


def main():
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    assert 1 <= len(data) <= 160, "entry must be 1-160 bytes"
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
