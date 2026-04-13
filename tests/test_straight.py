from poker.cards import parse_board
from poker.straight import (
    find_all_dgs_combos, find_all_oesd_combos, find_gutshots, find_oesds,
    is_double_gutshot, is_oesd, STRAIGHTS,
)


def test_straights_count():
    assert len(STRAIGHTS) == 10
    assert STRAIGHTS[0] == ("A", "2", "3", "4", "5")
    assert STRAIGHTS[-1] == ("T", "J", "Q", "K", "A")


def test_known_dgs_board_3_5_9():
    """Board 3-5-9: holding 6-7 is a DGS. Needs 4 and 8."""
    board_ranks = {"3", "5", "9"}
    hole_ranks = {"6", "7"}
    is_dgs, gutshots = is_double_gutshot(board_ranks, hole_ranks)
    assert is_dgs
    gaps = set(g[1] for g in gutshots)
    assert gaps == {"4", "8"}


def test_non_dgs_oesd():
    """Board 5-8-K: holding 6-7 is OESD, not DGS."""
    board_ranks = {"5", "8", "K"}
    hole_ranks = {"6", "7"}
    is_dgs, _ = is_double_gutshot(board_ranks, hole_ranks)
    assert not is_dgs


def test_oesd_detection():
    """Board 5-8-K: holding 6-7 should be OESD (needs 4 or 9)."""
    board_ranks = {"5", "8", "K"}
    hole_ranks = {"6", "7"}
    hit, oesds = is_oesd(board_ranks, hole_ranks)
    assert hit
    gaps = set(g[1] for g in oesds)
    assert gaps == {"4", "9"}


def test_find_all_dgs_combos_3_5_9():
    board = parse_board("3s 5h 9d")
    dgs = find_all_dgs_combos(board)
    assert ("6", "7") in dgs


def test_find_all_oesd_combos():
    board = parse_board("5s 8h Kd")
    oesd = find_all_oesd_combos(board)
    assert ("6", "7") in oesd


def test_no_dgs_board():
    board = parse_board("As Ah Ad")
    dgs = find_all_dgs_combos(board)
    assert isinstance(dgs, dict)


def test_turn_board():
    board = parse_board("3s 5h 9d Kc")
    dgs = find_all_dgs_combos(board)
    assert isinstance(dgs, dict)


def test_dgs_k7_on_9tj():
    """Board 9TJ: K7 is DGS needing 8 and Q."""
    board_ranks = {"9", "T", "J"}
    hole_ranks = {"K", "7"}
    is_dgs, gutshots = is_double_gutshot(board_ranks, hole_ranks)
    assert is_dgs
    gaps = set(g[1] for g in gutshots)
    assert gaps == {"8", "Q"}
