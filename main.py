"""Smart fridge group-chat one-liner for the Make.fun 2 AM bounty.

Drafts considered against the judge order (premise > punchline timing >
relatable specificity > originality > clean family English):
1. Fourth visit at 2 AM, Dad, and the leftovers still have not changed.
2. Family update at 2:07 AM: Dad opened me a fourth time to see whether
   the lasagna had texted back yet.
3. Fourth opening at 2:07 AM and the yogurt still is not answering, so
   somebody should tell Mom about the cheese drawer situation.

Revision pass: draft 1 ends on a flat observation, draft 2 has the
exact time and fourth opening but no social consequence, and draft 3
has the consequence buried mid-sentence. The final line below keeps
the family-chat framing first, the fourth opening and 2:07 AM stamp
early, a concrete lasagna detail, and saves the dating-the-cheese-
drawer turn for the very last words so the laugh lands at the end.
A second tightening cut filler words ("still", "and the") so it reads
like a real 2 AM chat message and the smaller byte count helps ties.
"""

import os

LINE = (
    "Family update, 2:07 AM: fourth opening, lasagna hasn't texted "
    "back, so I'm telling Mom Dad's dating the cheese drawer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
