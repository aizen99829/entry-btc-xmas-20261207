#!/usr/bin/env python3
"""Christmas Day Bitcoin Call - deterministic BTC forecast entry.

Writes one fixed analysis text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). No network, no randomness, no clock:
the same bytes are produced on every run.
"""

import os
import sys

TEXT = (
    "Bitcoin is $46,500 on 7 Dec 2026 (CoinGecko), from $59,622 on "
    "1 Dec to a $42,000 low on 4 Dec, then +8.6% to $46,704. Three "
    "drivers decide it. "
)
TEXT += (
    "(1) ETFs: $535.7m net outflows on 4 Dec (Farside) broke "
    "$50,000, but the bounce printed $46.6bn of 24h volume. "
    "(2) Supply: the Apr 2024 halving cut issuance to 450 BTC/day; "
    "only 20.12m of 21m BTC are mined, so new supply cannot meet "
    "rebounding demand. "
)
TEXT += (
    "(3) Leverage: the flush wiped over-leveraged longs and reset "
    "funding to neutral, so spot demand sets the next move. "
    "The 9 Dec Fed decision is the swing factor: dovish lifts risk "
    "assets; hawkish retests $42,000. "
)
TEXT += (
    "Prediction: $52,000 on Christmas Day, 25 Dec 2026, range "
    "$44,000-$58,000; 60% confident. Wrong if ETFs print 3 straight "
    "days of outflows over $300m, or BTC closes under $42,000 "
    "before 15 Dec."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    sys.stdout.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
