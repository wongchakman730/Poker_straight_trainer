import random
from poker.cards import Card, full_deck
from poker.straight import find_all_dgs_combos, find_all_oesd_combos


def random_board(n: int) -> list[Card]:
    return random.sample(full_deck(), n)


def random_dgs_board(n: int, max_retries: int = 1000) -> list[Card]:
    for _ in range(max_retries):
        board = random_board(n)
        if find_all_dgs_combos(board):
            return board
    raise RuntimeError(f"Could not find a board with DGS combos after {max_retries} retries")


def random_oesd_board(n: int, max_retries: int = 1000) -> list[Card]:
    for _ in range(max_retries):
        board = random_board(n)
        if find_all_oesd_combos(board):
            return board
    raise RuntimeError(f"Could not find a board with OESD combos after {max_retries} retries")


def random_dgs_or_oesd_board(n: int, max_retries: int = 1000) -> list[Card]:
    for _ in range(max_retries):
        board = random_board(n)
        if find_all_dgs_combos(board) or find_all_oesd_combos(board):
            return board
    raise RuntimeError(f"Could not find a board with DGS/OESD combos after {max_retries} retries")
