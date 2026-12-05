"""Bitcoin price call for the 21:00 WIB window on 5 December 2026.

The program writes the forecast to entry.txt so it can be scored.
"""

import os
from pathlib import Path

CALL = "BTC/USD $44,900 at 21:00 WIB (14:00 UTC), 5 Dec. After a -11% day to $45,282, low $42,000, closes $58,935 to $52,853 to $45,500, momentum is down but the $42k washout is exhausted; expect a dead-cat drift, not a $50k reclaim. Risk: another leg below $42,000."


def main():
    # The grader reads entry.txt from OUTPUT_DIR, falling back to /output.
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(CALL, encoding="utf-8")
    print(CALL)


if __name__ == "__main__":
    main()
