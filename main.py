#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line -- round 3 entry.

Writes the chosen one-line plan to /output/entry.txt (override the
destination with the ENTRY_OUTPUT environment variable for local tests).

The entry is a single fixed string: fully deterministic, stdlib only,
no network, no clock, no randomness. Gate: entry.txt must be UTF-8
text of 1-240 characters, one line.
"""

import os

# Chosen plan (round 3): bake-and-sell cookies.
# - Split of the $25: $18 ingredients (flour, sugar, eggs, boxes)
#   + $7 flyers = $25 exactly.
# - Target: 60 cookies x $2 = $120 by Sunday (checkable arithmetic:
#   revenue $120, profit $95 after the $25 outlay).
# - First step today: take pre-orders today, bake tonight.
# - Fallback: if day 1 sells under 10, cut to $1.50 and bundle
#   buy-3-for-$4, so slow stock still moves before day 7.
# - Route differs from r1 (thrift-jacket resale) and r2 (car washing):
#   this one manufactures the product, so supply never depends on
#   finding stock or on neighbours booking a service.
ENTRY = (
    "Buy $18 of flour, sugar, eggs and boxes plus $7 of flyers; "
    "bake 60 cookies tonight, sell at $2 each to neighbours and "
    "coworkers, $120 by Sunday; take pre-orders today, and if day 1 "
    "sells under 10, cut to $1.50 and offer buy-3-for-$4."
)


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = ENTRY
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
