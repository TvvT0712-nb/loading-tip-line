"""Write one loading-screen tip for surviving everyday adult life.

The field is crowded with laundry chairs, rent day, inboxes, and
save/respawn jokes, so the candidates below were scored on the published
judge brief: a small familiar chore, one clean turn, loading-screen voice
(second person, fake helpfulness), and quotability -- with a penalty for
topics the rest of the field already owns.
"""

from pathlib import Path

# (tip, chore_specificity, clean_turn, loading_voice, quotability, crowded_penalty)
CANDIDATES = [
    ("Tip: Fold the laundry before it becomes a chair with sleeves.", 3, 3, 4, 3, 5),
    ("Tip: Save before rent day, because adulthood has no respawn point.", 2, 2, 4, 2, 5),
    ("Tip: Empty your inbox nightly, or it refills like a haunted well.", 3, 3, 4, 2, 4),
    ("Tip: If you reheat the same coffee a fourth time, drink it cold; "
     "the microwave has filed a restraining order.", 5, 5, 4, 5, 1),
    ("Tip: Empty the dishwasher before dinner, or you will wash one plate "
     "like a raccoon guarding a single coin.", 5, 4, 4, 4, 1),
    ("Tip: Take your parked-car minute; once you open the front door, "
     "every side quest in the house activates.", 4, 4, 5, 5, 2),
    ("Tip: Set the microwave clock, or it will blink 12:00 forever "
     "like it is waiting for you to confess.", 5, 4, 4, 4, 0),
    ("Tip: Reboot the router before accusing anyone; the villain has "
     "been blinking in the corner all along.", 4, 4, 4, 3, 0),
    ("Tip: Keep only lids that fit a container you own; the rest are "
     "souvenirs from meals you no longer remember.", 5, 4, 4, 4, 1),
    ("Tip: Replace the toilet roll you finished; future you is not "
     "a side character.", 5, 4, 4, 4, 2),
    ("Tip: Defrost dinner before noon, or tonight's menu is a brick "
     "with ambitions.", 4, 4, 4, 4, 1),
    ("Tip: Clear the shower drain monthly, or the hairball becomes "
     "the only thing in your home that's thriving.", 5, 5, 5, 5, 0),
]

MAX_WORDS = 25
MAX_CHARS = 160


def score(candidate):
    tip, chore, turn, voice, quotable, crowded = candidate
    # Judge brief order: chore first, then the turn, voice, quotability.
    return chore * 3 + turn * 3 + voice * 2 + quotable * 2 - crowded * 2


def valid(tip):
    return (
        1 <= len(tip) <= MAX_CHARS
        and len(tip.split()) <= MAX_WORDS
        and tip.endswith(".")
        and tip.count(".") == 1
    )


def choose_tip():
    ranked = sorted(
        (c for c in CANDIDATES if valid(c[0])),
        key=lambda c: (score(c), -len(c[0])),
        reverse=True,
    )
    return ranked[0][0]


def main():
    tip = choose_tip()
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(tip + "\n", encoding="utf-8")
    except OSError:
        # Local run outside the grader sandbox.
        Path("entry.txt").write_text(tip + "\n", encoding="utf-8")
    print(tip)


if __name__ == "__main__":
    main()
