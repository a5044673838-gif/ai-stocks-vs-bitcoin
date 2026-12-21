"""AI stocks or Bitcoin: one line, one year out.

The entry backs Bitcoin on valuation asymmetry: AI names already
discount flawless execution, while Bitcoin still discounts doubt.
When expectations are that lopsided, the doubt side has more room
to reprice upward over twelve months.

Structure of the line, in order:
1. The call first, naming both sides and the twelve-month horizon,
   so conviction is settled before the reason begins.
2. A parallel contrast (perfection against doubt) that carries the
   whole argument in one breath.
3. A short closing claim that converts the contrast into a
   prediction about speed of repricing, which is the part a reader
   remembers.
"""

import os

ENTRY = (
    "Bitcoin will outperform AI stocks over the next 12 months: "
    "AI is priced for perfection, Bitcoin is priced for doubt "
    "\u2014 and doubt reprices faster."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def check_entry(entry: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    if not 1 <= len(entry) + 1 <= MAX_CHARS:
        raise ValueError("entry plus newline must fit the 180-char gate")
    for required in ("AI stocks", "Bitcoin", "next 12 months"):
        if required not in entry:
            raise ValueError(f"entry must name {required!r}")


def main() -> None:
    check_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
