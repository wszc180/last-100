#!/usr/bin/env python3
"""What You'd Do With Your Last $100 -- make.fun entry.

Candidates considered (v3 final: fishing rod, tightened to 179 chars --
exact amounts add to $100, a confession in the tail; v1 train ticket and
v3 food-bank/lottery kept above for the record):
1. I'd buy a $100 train ticket home with no return, because the last
   hundred isn't for saving -- it's for showing up at my mom's door
   before she has to ask why I stopped coming.
2. I'd buy Dad the $79 fishing rod he keeps putting back on the shelf,
   spend $21 on bait and gas, and watch him pretend it's just another
   Saturday -- because my last $100 should buy the day he stops saying
   "maybe next time."
3. I'd spend $60 on groceries for the food bank, $38 on a cake for my
   kid's birthday, and $2 on a lottery ticket -- because my last $100
   should feed strangers, feed family, and still leave room for a miracle.
"""

import os

LINE = (
    "I'd buy Dad the $79 rod he always puts back, spend $21 on bait "
    "and gas, and watch him pretend it's another Saturday -- my last "
    "$100 buys the day he stops saying 'maybe next time.'"
)

MAX_CHARS = 180


def main() -> None:
    text = LINE
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text.encode("utf-8")) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} UTF-8 chars, got "
        f"{len(text.encode('utf-8'))}"
    )
    assert text.strip() == text, "entry must have no edge whitespace"
    print(text)
    entry_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.txt"
    )
    try:
        with open(entry_path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        # Scorer runs the repo read-only (/bot is 0444/0555); only
        # /output is writable, so a failed local write must not fail.
        pass
    # Judge reads /output/entry.txt (sealed gate); keep ./entry.txt too.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
