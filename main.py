#!/usr/bin/env python3
"""Bitcoin price call entry (round 3).

Writes a single fixed forecast text to entry.txt inside the output
directory ($MAKEFUN_OUTPUT_DIR when set, otherwise /output).
Python standard library only; no network access, no installs.
"""

import os

TEXT = (
    "BTC $47,000 by 21:00 WIB 5 Dec 2026. "
    "~$44,101 (CoinGecko, -15.38%) after NSA quantum-warning wick to "
    "$42,500; reclaimed $44,886 (23:00 UTC), Fear & Greed 4, record low. "
    "$51,802-$42,500 fall: 50% retracement $47,151, "
    "$47,000 sits just under it. "
    "Dead on hourly close below $42,500."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
