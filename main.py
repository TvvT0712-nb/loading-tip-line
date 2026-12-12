"""One loading-screen tip for surviving everyday adult life.

Scored on a small familiar chore, one clean turn, loading-screen
voice (second person, fake helpfulness), and quotability, minus a
penalty for topics the rest of the field already owns.
"""

import os

# (tip, chore, turn, voice, quotability, crowded_penalty)
CANDIDATES = [
    ("Tip: Clear the shower drain monthly, or the hairball becomes "
     "the only thing in your home that's thriving.", 5, 5, 5, 5, 0),
    ("Tip: Check the fridge door seal before blaming the leftovers; "
     "warm air is just rent you're paying to nobody.",
     4, 4, 4, 4, 0),
    ("Tip: Put the keys in the same bowl every night, or tomorrow "
     "starts with a scavenger hunt you designed.", 4, 4, 5, 4, 1),
    ("Tip: Water the plant before it writes a memoir about neglect.",
     3, 4, 4, 4, 2),
    ("Tip: Sharpen the kitchen knife monthly; a dull blade is just "
     "a spoon with confidence.", 4, 4, 4, 5, 0),
    ("Tip: Label the leftovers with a date, or the fridge becomes "
     "an archaeology site with snacks.", 4, 4, 4, 4, 1),
    ("Tip: Run the washing machine empty once a month; even the "
     "cleaner needs a bath.", 4, 4, 4, 4, 0),
]


def score(candidate):
    tip, chore, turn, voice, quote, crowded = candidate
    assert "\n" not in tip and len(tip) <= 200
    return chore + turn + voice + quote - crowded


def main():
    best = max(CANDIDATES, key=score)[0]
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(best)


if __name__ == "__main__":
    main()
