#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a single deterministic English Bitcoin analysis ending in a
Christmas Day 2026 price call to <MAKEFUN_OUTPUT_DIR>/entry.txt.

Standard library only. No network, no randomness, no clock: the entry
is a fixed string constant, so every run produces identical bytes.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin trades near $46,300 on 7 December 2026, hours after a "
    "capitulation wick to $40,953 \u2014 its lowest since January 2024 "
    "\u2014 followed by a 6% snap-back. The flow picture is still "
    "hostile: US spot ETFs have lost $1.4 billion in December's first "
    "four sessions, including $716 million on 3 December, after a "
    "record $6.2 billion November outflow. But positioning has reset: "
    "perpetual funding sits near zero and Deribit's 30-day future "
    "trades in backwardation, so the levered longs are gone. "
    "Post-halving issuance is only 450 BTC a day, so any pause in ETF "
    "redemptions lets thin year-end liquidity work upward. Christmas "
    "Day call: $52,000, range $44,000-$58,000, 55% confidence. This "
    "fails if ETFs shed another $1 billion before 18 December, or "
    "BTC closes a day below $40,000."
)


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8", newline="")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
