from itertools import combinations
from collections import defaultdict
from poker.cards import Card, RANK_CHARS, rank_val, remaining_deck

# All 10 five-card straight sequences by rank char
# Ace-low (A2345) through Ace-high (TJQKA)
STRAIGHTS: list[tuple[str, ...]] = []
_ORDER = "A23456789TJQKA"
for i in range(10):
    STRAIGHTS.append(tuple(_ORDER[i : i + 5]))


def find_gutshots(board_ranks: set[str], hole_ranks: set[str]) -> list[tuple[tuple[str, ...], str]]:
    """Return list of (straight_seq, missing_rank) for each gutshot with interior gap."""
    all_ranks = board_ranks | hole_ranks
    results = []
    for seq in STRAIGHTS:
        seq_set = set(seq)
        missing = seq_set - all_ranks
        if len(missing) != 1:
            continue
        gap = missing.pop()
        idx = seq.index(gap)
        if idx == 0 or idx == 4:
            continue  # end gap = OESD, not gutshot
        if not (hole_ranks & seq_set):
            continue
        results.append((seq, gap))
    return results


def find_oesds(board_ranks: set[str], hole_ranks: set[str]) -> list[tuple[tuple[str, ...], str]]:
    """Return list of (straight_seq, missing_rank) for each OESD (end gap)."""
    all_ranks = board_ranks | hole_ranks
    results = []
    for seq in STRAIGHTS:
        seq_set = set(seq)
        missing = seq_set - all_ranks
        if len(missing) != 1:
            continue
        gap = missing.pop()
        idx = seq.index(gap)
        if idx != 0 and idx != 4:
            continue  # interior gap = gutshot, not OESD
        if not (hole_ranks & seq_set):
            continue
        results.append((seq, gap))
    return results


def is_double_gutshot(board_ranks: set[str], hole_ranks: set[str]) -> tuple[bool, list[tuple[tuple[str, ...], str]]]:
    """Check if hole cards form a double gutshot with the board."""
    gutshots = find_gutshots(board_ranks, hole_ranks)
    if len(gutshots) < 2:
        return False, []
    gap_ranks = set(g[1] for g in gutshots)
    if len(gap_ranks) < 2:
        return False, []
    return True, gutshots


def is_oesd(board_ranks: set[str], hole_ranks: set[str]) -> tuple[bool, list[tuple[tuple[str, ...], str]]]:
    """Check if hole cards form an open-ended straight draw with the board.
    OESD = two straights each missing one card on opposite ends (8 outs)."""
    oesds = find_oesds(board_ranks, hole_ranks)
    if len(oesds) < 2:
        return False, []
    gap_ranks = set(g[1] for g in oesds)
    if len(gap_ranks) < 2:
        return False, []
    return True, oesds


def _find_combos(board: list[Card], check_fn) -> dict[tuple[str, str], list[dict]]:
    """Generic combo finder using a check function."""
    board_ranks = set(c.rank for c in board)
    deck = remaining_deck(board)
    results: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for c1, c2 in combinations(deck, 2):
        hole_ranks = {c1.rank, c2.rank}
        hit, draws = check_fn(board_ranks, hole_ranks)
        if hit:
            rp = tuple(sorted([c1.rank, c2.rank], key=rank_val))
            results[rp].append({"cards": (c1, c2), "draws": draws})
    return dict(results)


def find_all_dgs_combos(board: list[Card]) -> dict[tuple[str, str], list[dict]]:
    return _find_combos(board, is_double_gutshot)


def find_all_oesd_combos(board: list[Card]) -> dict[tuple[str, str], list[dict]]:
    return _find_combos(board, is_oesd)


def find_all_dgs_and_oesd_combos(board: list[Card]) -> tuple[dict, dict]:
    """Return (dgs_combos, oesd_combos) for a board."""
    return find_all_dgs_combos(board), find_all_oesd_combos(board)


def explain_draw(rank_pair: tuple[str, str], draws: list[tuple[tuple[str, ...], str]], label: str) -> str:
    """Generate a human-readable explanation of a draw."""
    lines = [f"  Hand: {rank_pair[0]}{rank_pair[1]} ({label})"]
    seen = set()
    for seq, gap in draws:
        key = (seq, gap)
        if key in seen:
            continue
        seen.add(key)
        straight_str = "-".join(seq)
        lines.append(f"    Needs [{gap}] to complete {straight_str}")
    return "\n".join(lines)
