"""One loading-screen tip for real life, picked by pairwise-style scoring.

Revision diagnosis (R4: rank 328/4024): the shower-drain hairball line
was specific but its turn was gentle self-deprecation, it carried no
concrete time or number, and its voice could belong to any tip. This
pool is all-new scenes scored on the judge axes -- specificity, turn,
voice, quotability -- minus a crowded-topic penalty. Crowded ground
(laundry chairs, rent day, inboxes, respawns, snooze buttons, coffee,
passwords, dying plants) is excluded from the pool entirely.
"""

import os

# (tip, specificity, turn, voice, quotability, crowded_penalty)
CANDIDATES = [
    ("Tip: Change the smoke-alarm battery today; left alone, it saves "
     "its first chirp for 3:07 a.m., when the whole house is listening.",
     5, 5, 5, 5, 0),
    ("Tip: Stop the microwave at 0:01 — nobody needs it announcing "
     "your 2 a.m. cheese to the entire house.", 5, 4, 5, 5, 0),
    ("Tip: Set your bag down gently at self-checkout; the machine is "
     "already deciding whether to accuse you of theft.", 5, 5, 4, 4, 0),
    ("Tip: Flossing the night before the dentist fools no one; your "
     "gums have already agreed to testify.", 4, 5, 4, 5, 0),
    ("Tip: Carry every grocery bag in one trip. Purple fingers are "
     "just your body filing a formal complaint.", 5, 4, 4, 5, 1),
    ("Tip: If one screw is left after the bookshelf, it is not a "
     "spare. It is evidence.", 4, 5, 4, 5, 1),
    ("Tip: Printers can smell a deadline. Print the night before, "
     "while yours still thinks you have options.", 4, 4, 5, 4, 1),
    ("Tip: Fold the fitted sheet into a ball with confidence; nobody "
     "alive can prove you did it wrong.", 4, 4, 4, 5, 1),
    ("Tip: Load the dishwasher however you like. Someone who loves "
     "you will silently reload it correctly.", 4, 4, 4, 4, 0),
    ("Tip: Every battery in the junk drawer is dead. That drawer is "
     "not storage, it is a tiny cemetery.", 4, 4, 4, 4, 0),
    ("Tip: Miss one traffic light in the captcha and you will doubt "
     "every red light you have ever seen.", 4, 4, 4, 4, 1),
    ("Tip: Scroll past the recipe's childhood memories; the chicken "
     "is at the bottom, waiting like everyone else.", 4, 4, 4, 4, 0),
    ("Tip: Reply 'sounds good!' in the group chat and you have agreed "
     "to a plan nobody will ever make.", 4, 4, 4, 4, 1),
    ("Tip: Test the shopping cart before you enter; one wheel has "
     "already chosen a different aisle.", 4, 4, 4, 4, 0),
    ("Tip: Pressing 'close door' does nothing, but it tells the "
     "elevator exactly how much you fear small talk.", 4, 4, 4, 4, 0),
    ("Tip: Wait home all day for the package. It arrives during the "
     "exact four minutes you finally shower.", 5, 4, 4, 4, 1),
    ("Tip: The fuel light is not a challenge. Your car is not "
     "impressed by how far you can push it.", 3, 4, 4, 4, 1),
    ("Tip: Carry an umbrella and it will not rain. Leave it home and "
     "the sky has been waiting for this.", 3, 4, 4, 4, 2),
    ("Tip: Write down where you hid the gift. December you trusts "
     "October you far too much.", 5, 5, 5, 4, 0),
    ("Tip: Move the laundry to the dryer now; wet clothes left "
     "overnight develop the confidence of a swamp.", 5, 5, 4, 5, 1),
    ("Tip: Label leftovers with the date, not 'recent.' Future you "
     "is an optimist with a weak stomach.", 5, 5, 5, 4, 0),
    ("Tip: Put the spare key somewhere you'll remember in a storm, "
     "not somewhere clever you'll admire from the porch.", 5, 5, 4, 4, 0),
]


def valid(tip):
    """Entry gate: one line, non-empty, at most 200 characters."""
    return bool(tip) and "\n" not in tip and len(tip) <= 200


def score(candidate):
    tip, specificity, turn, voice, quote, crowded = candidate
    assert valid(tip), tip
    return specificity + turn + voice + quote - crowded


def choose_tip():
    return max(CANDIDATES, key=score)[0]


def main():
    tip = choose_tip()
    assert valid(tip)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(tip + "\n")


if __name__ == "__main__":
    main()
