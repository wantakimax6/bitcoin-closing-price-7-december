#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one short text to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt):
exactly one Bitcoin price in USD for the Binance BTC/USDT daily close on
7 December 2026, plus one sentence of concrete reasoning.

The call (checked live, 2026-12-05 ~20:42 UTC, CoinGecko public API):
  - BTC spot: $43,302; intraday wick low $43,276
  - 7-day path: $59,962 (30 Nov) -> $59,552 -> $59,633 -> $58,890
    -> $52,886 (4 Dec) -> $43,302 (5 Dec): a ~28% slide in five days,
    a capitulation flush, not a slow bleed.
After a flush that steep, forced sellers are exhausted and dip buyers
defend the $43,000 psychological level; the bounce reclaims $44,000
into the 7 December daily close. $44,218 sits ~2% above spot: a modest
oversold bounce off the defended level, not a round-number guess.
"""

import os
from pathlib import Path

# Exactly one price call + one sentence of reasoning. 196 characters,
# inside the gate's 1-240 character window.
ENTRY_TEXT = (
    "Bitcoin closes 7 December 2026 at $44,218. "
    "After a capitulation wick to $43,276 ends a 28% five-day slide, "
    "dip buyers defend the $43,000 level and lift BTC back above "
    "$44,000 into the daily close."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY_TEXT, encoding="utf-8")
    print(f"Wrote {len(ENTRY_TEXT)} characters to {out_path}")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
