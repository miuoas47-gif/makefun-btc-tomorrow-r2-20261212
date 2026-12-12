#!/usr/bin/env python3
"""BTC Tomorrow: one sharp one-line call.

Writes the entry line to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output) and prints the same line to stdout.
"""

import os
import sys

# Direction: down. Levels: $47,700 rejection, $46,200 target,
# $45,600 fragile floor. Reason: exhausted dip-buying in thin
# weekend liquidity after a sharp bounce off the lows.
ENTRY = (
    "BTC fades tomorrow: rejected at $47,700, it slides to $46,200 "
    "as dip-buyers exhaust and weekend liquidity thins above a fragile $45,600 floor."
)


def main():
    # The call must stay exactly one line; fail loudly rather than
    # ever emitting a malformed entry.
    assert "\n" not in ENTRY and 120 <= len(ENTRY) <= 155
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
