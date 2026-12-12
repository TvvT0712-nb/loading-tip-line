import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from main import CANDIDATES, choose_tip, valid


def test_all_candidates_pass_gate():
    for tip, *_ in CANDIDATES:
        assert valid(tip), tip


def test_chosen_tip_is_single_sentence_within_caps():
    tip = choose_tip()
    assert len(tip.split()) <= 25
    assert 1 <= len(tip) <= 160
    assert tip.startswith("Tip:")


def test_chosen_tip_avoids_crowded_topics():
    tip = choose_tip().lower()
    for crowded in ("laundry", "rent", "inbox", "respawn", "save point"):
        assert crowded not in tip
