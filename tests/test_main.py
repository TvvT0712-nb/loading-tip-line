import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from main import CANDIDATES, choose_tip, score, valid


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
    for crowded in ("laundry", "rent", "inbox", "respawn", "save point",
                    "snooze", "coffee", "password"):
        assert crowded not in tip


def test_pool_is_at_least_fifteen_fresh_candidates():
    assert len(CANDIDATES) >= 15
    tips = [tip for tip, *_ in CANDIDATES]
    assert len(set(tips)) == len(tips)
    assert not any("hairball" in tip or "shower drain" in tip
                   for tip in tips)


def test_every_candidate_single_line_within_200():
    for tip, *_ in CANDIDATES:
        assert "\n" not in tip and 1 <= len(tip) <= 200, tip


def test_winner_beats_every_other_candidate():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    assert score(ranked[0]) > score(ranked[1])
    assert ranked[0][0] == choose_tip()
