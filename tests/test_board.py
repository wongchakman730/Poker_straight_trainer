from poker.board import random_board, random_dgs_board, random_oesd_board, random_dgs_or_oesd_board
from poker.straight import find_all_dgs_combos, find_all_oesd_combos


def test_random_board_flop():
    assert len(random_board(3)) == 3


def test_random_board_turn():
    assert len(random_board(4)) == 4


def test_random_dgs_board_has_combos():
    board = random_dgs_board(3)
    assert len(find_all_dgs_combos(board)) > 0


def test_random_oesd_board_has_combos():
    board = random_oesd_board(3)
    assert len(find_all_oesd_combos(board)) > 0


def test_random_dgs_or_oesd_board():
    board = random_dgs_or_oesd_board(3)
    assert find_all_dgs_combos(board) or find_all_oesd_combos(board)
