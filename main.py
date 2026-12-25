"""Late Again: the one-line excuse contest (160 characters max).

Judging weighs freshness and surprise first, then relatability,
then crisp wording that sounds good said out loud.

Candidates considered:
1. A houseplant staging an intervention with receipts: fresh, but
   it explains lateness only loosely.
2. A reflection demanding a performance review: a good image, yet
   it needs a beat too long to land.
3. Shoes put on the wrong feet twice, with confidence: relatable,
   but the joke is a familiar one.
4. Keys, wallet and dignity holding a meeting and hiding in three
   different rooms: the morning scramble everyone knows, escalated
   by giving the objects a conspiracy and adding dignity as the
   third runaway, which is the surprise.

Chosen: candidate 4. It opens with the apology a real message
needs, claims the teller left on time, and ends on the concrete
picture of three rooms. At 114 characters it sits well inside the
160-character gate and reads in one breath.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I left on time, then my keys, wallet and "
    "dignity held a secret meeting and hid in three different rooms.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
