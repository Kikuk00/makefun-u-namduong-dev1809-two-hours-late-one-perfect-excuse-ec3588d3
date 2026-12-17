"""Two Hours Late, One Perfect Excuse — editor pass.

Judge order: on-scenario boss text after oversleeping 2 hours >
funniest > relatable > original > believable. Dream applause still
wins as a fresh twist on the stock alarm line. Editor changes vs the
151-char draft, all inside the binding 25-word cap: "applause for
dream-presenting Q3 forecast, so I stayed for questions" recast as
"applause during my dream Q3-forecast presentation; I took audience
questions" — grammatical, and "took audience questions" is the
funnier, more committed bit — and the kicker now opens with the
flustered apology a real panicked worker sends ("Sorry, breakfast's
mine"). Repair pass: "took" becomes "fielded" (the committed,
professional verb sells the bit) and "until" relaxes to texting
"till". The 6:40 / 8:47 times keep the two hours concrete and
Ms. Patel grounds it as a real boss text. 167 chars (gate 1-180),
25 words.
"""

import os

ENTRY = (
    "Ms. Patel, I'm two hours late: my 6:40 alarm became applause "
    "during my dream Q3-forecast presentation; I fielded audience "
    "questions till 8:47. Sorry, breakfast's mine."
)

assert len(ENTRY) == 167, len(ENTRY)
assert len(ENTRY.split()) == 25, len(ENTRY.split())
assert 1 <= len(ENTRY) <= 180
assert len(ENTRY.split()) <= 25


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
