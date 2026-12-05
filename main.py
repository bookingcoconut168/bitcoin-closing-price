#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December.

Writes a single exact BTC price call plus one sentence of reasoning to
/output/entry.txt (or ./output/entry.txt when /output is unavailable).

The call is grounded on the live CoinGecko BTC price fetched at build time:
  BTC $42,831 USD, -6.25% in 24h, -27.87% in 7 days,
  24h low $41,034, 24h high $45,709, fetched 2026-12-06 07:46 +08
  (2026-12-05 23:46 UTC).
Target: Binance BTC/USDT daily close at 00:00 UTC on 7 December 2026.

Deterministic: no network, no clock, no randomness. The program writes the
same bytes on every run.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes at $41,960 on 7 December. The 27.9% flush broke $45,000 "
    "support and set off a long-liquidation cascade, and with thin weekend "
    "liquidity, forced selling drags the close to just above the $41,034 low."
)


def main() -> None:
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(ENTRY_TEXT)
            print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
