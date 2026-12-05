#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a 280-character BTC/USD forecast to /output/entry.txt.
Forecast for 21:00 WIB (14:00 UTC) on 5 December 2026.
"""
import os

FORECAST = (
    "BTC/USD $44,900 at 21:00 WIB (14:00 UTC), 5 Dec. "
    "After a -11% day to $45,282, low $42,000, closes $58,935 to "
    "$52,853 to $45,500, momentum is down but the $42k washout is "
    "exhausted; expect a dead-cat drift, not a $50k reclaim. "
    "Risk: another leg below $42,000."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print(FORECAST)


if __name__ == "__main__":
    main()
