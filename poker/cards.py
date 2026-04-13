from itertools import product
import random

RANK_CHARS = "A23456789TJQK"
RANK_VALUES = {c: i for i, c in enumerate(RANK_CHARS)}
SUIT_CHARS = "shdc"


class Card:
    __slots__ = ("rank", "suit")

    def __init__(self, rank: str, suit: str):
        self.rank = rank
        self.suit = suit

    def __repr__(self):
        return f"[{self.rank}{self.suit}]"

    def __eq__(self, other):
        return self.rank == other.rank and self.suit == other.suit

    def __hash__(self):
        return hash((self.rank, self.suit))

    @staticmethod
    def from_str(s: str) -> "Card":
        """Parse 'Ah', '3d', 'Ts' etc."""
        return Card(s[0].upper(), s[1].lower())


def full_deck() -> list[Card]:
    return [Card(r, s) for r in RANK_CHARS for s in SUIT_CHARS]


def remaining_deck(board: list[Card]) -> list[Card]:
    used = set(board)
    return [c for c in full_deck() if c not in used]


def parse_board(s: str) -> list[Card]:
    """Parse space-separated cards like 'Ah 3d Ts'."""
    return [Card.from_str(t) for t in s.split()]


def rank_val(r: str) -> int:
    return RANK_VALUES[r]
