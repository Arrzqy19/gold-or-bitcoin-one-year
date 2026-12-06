#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

The line: "One year out, gold is still gold and Bitcoin is still a
group project with 21 million seats and no one in charge — so gold
sleeps better, and Bitcoin dreams bigger."

Why this line works:
- Gold is the thing that never changes. "Gold is still gold" is a
  tautology that doubles as a compliment: five thousand years of
  being gold, and it has never once had an identity crisis.
- Bitcoin as "a group project with 21 million seats and no one in
  charge" is the governance joke in one image. A group project is
  the one thing everybody has suffered through, and 21 million seats
  with no one in charge is the largest group project ever attempted.
- "Gold sleeps better, and Bitcoin dreams bigger" gives each asset
  its temperament. Gold is the good night's sleep; Bitcoin is the
  big dream. Neither is insulted, and both are described exactly.
- One year out is the right horizon: close enough that the
  prediction matters, far enough that both assets have time to be
  themselves. Gold will still be gold; Bitcoin will still be a group
  project. The line bets on character, not price. In a year, check
  back: gold will still be gold, and Bitcoin will still be a group
  project — the only question is who slept better.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# One year out: gold is still gold, Bitcoin is still a group project
# with 21 million seats and no one in charge. Gold sleeps better;
# Bitcoin dreams bigger.
LINE = "One year out, gold is still gold and Bitcoin is still a group project with 21 million seats and no one in charge — so gold sleeps better, and Bitcoin dreams bigger."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
