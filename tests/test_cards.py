from poker.cards import Card, full_deck, remaining_deck, parse_board, rank_val


def test_full_deck():
    deck = full_deck()
    assert len(deck) == 52
    assert len(set(deck)) == 52


def test_card_from_str():
    c = Card.from_str("Ah")
    assert c.rank == "A" and c.suit == "h"
    assert repr(c) == "[Ah]"


def test_card_equality():
    assert Card("A", "h") == Card("A", "h")
    assert Card("A", "h") != Card("A", "s")


def test_remaining_deck():
    board = parse_board("Ah Ks 3d")
    rem = remaining_deck(board)
    assert len(rem) == 49
    assert Card("A", "h") not in rem


def test_rank_val_ordering():
    assert rank_val("A") < rank_val("2") < rank_val("K")


def test_parse_board():
    board = parse_board("Ah Ks 3d")
    assert len(board) == 3
    assert board[0] == Card("A", "h")
