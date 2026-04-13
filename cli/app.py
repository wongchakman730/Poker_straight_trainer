from poker.cards import Card, rank_val, RANK_CHARS
from poker.straight import (
    find_all_dgs_combos, find_all_oesd_combos, find_all_dgs_and_oesd_combos, explain_draw,
)
from poker.board import random_board, random_dgs_board, random_oesd_board, random_dgs_or_oesd_board

# Draw types
DGS = "dgs"
OESD = "oesd"
BOTH = "both"

MODES = {
    "1": ("Flop", 3, DGS, True),
    "2": ("Flop", 3, DGS, False),
    "3": ("Turn", 4, DGS, True),
    "4": ("Turn", 4, DGS, False),
    "5": ("Flop", 3, OESD, True),
    "6": ("Flop", 3, OESD, False),
    "7": ("Turn", 4, OESD, True),
    "8": ("Turn", 4, OESD, False),
    "9": ("Flop", 3, BOTH, True),
    "10": ("Flop", 3, BOTH, False),
    "11": ("Turn", 4, BOTH, True),
    "12": ("Turn", 4, BOTH, False),
}

DRAW_LABELS = {DGS: "Double Gutshot", OESD: "Open-Ended Straight Draw", BOTH: "OESD + Double Gutshot"}


def display_board(board: list[Card]) -> str:
    return " ".join(repr(c) for c in board)


def parse_input(s: str) -> set[tuple[str, str]]:
    """Parse user input like '57, T7, none' into a set of sorted rank pairs."""
    s = s.strip().lower()
    if s in ("none", "0", ""):
        return set()
    pairs = set()
    for token in s.replace(",", " ").split():
        token = token.upper().strip()
        if len(token) == 2 and token[0] in RANK_CHARS and token[1] in RANK_CHARS:
            rp = tuple(sorted(token, key=rank_val))
            pairs.add(rp)
    return pairs


def score_answer(user: set[tuple[str, str]], correct: set[tuple[str, str]]) -> tuple[set, set, set]:
    return user & correct, correct - user, user - correct


def get_board(n, draw_type, guaranteed):
    if not guaranteed:
        return random_board(n)
    if draw_type == DGS:
        return random_dgs_board(n)
    if draw_type == OESD:
        return random_oesd_board(n)
    return random_dgs_or_oesd_board(n)


def get_correct(board, draw_type):
    """Returns dict of rank_pair -> list of {cards, draws, label}."""
    results = {}
    if draw_type in (DGS, BOTH):
        for rp, combos in find_all_dgs_combos(board).items():
            results[rp] = {"combos": combos, "label": "DGS"}
    if draw_type in (OESD, BOTH):
        for rp, combos in find_all_oesd_combos(board).items():
            if rp in results:
                # Same rank pair is both DGS and OESD — keep both labels
                results[rp]["label"] = "DGS + OESD"
                results[rp]["combos_oesd"] = combos
            else:
                results[rp] = {"combos": combos, "label": "OESD"}
    return results


def show_results(user_pairs, correct_data, draw_type):
    correct_pairs = set(correct_data.keys())
    got, missed, wrong = score_answer(user_pairs, correct_pairs)

    label = DRAW_LABELS[draw_type]
    print(f"\n--- Results ---")
    print(f"Total {label} rank combos: {len(correct_pairs)}")

    if got:
        print(f"\n✓ Correct ({len(got)}):")
        for rp in sorted(got, key=lambda x: (rank_val(x[0]), rank_val(x[1]))):
            print(f"  {rp[0]}{rp[1]} ({correct_data[rp]['label']})")

    if missed:
        print(f"\n✗ Missed ({len(missed)}):")
        for rp in sorted(missed, key=lambda x: (rank_val(x[0]), rank_val(x[1]))):
            print(f"  {rp[0]}{rp[1]} ({correct_data[rp]['label']})")

    if wrong:
        print(f"\n✗ Wrong ({len(wrong)}):")
        for rp in sorted(wrong, key=lambda x: (rank_val(x[0]), rank_val(x[1]))):
            print(f"  {rp[0]}{rp[1]}")

    if not got and not missed:
        print(f"\n✓ Correct! No {label.lower()} draws on this board.")

    # Detailed explanations
    if correct_data:
        print(f"\n--- Detailed Explanations ---")
        for rp in sorted(correct_data.keys(), key=lambda x: (rank_val(x[0]), rank_val(x[1]))):
            info = correct_data[rp]
            draws = info["combos"][0]["draws"]
            print(f"\n{explain_draw(rp, draws, info['label'])}")
            if "combos_oesd" in info:
                oesd_draws = info["combos_oesd"][0]["draws"]
                for seq, gap in oesd_draws:
                    print(f"    Needs [{gap}] to complete {'-'.join(seq)}  (OESD)")
            print(f"    Suited combos: {len(info['combos'])}")


def run_quiz():
    print("=== Poker Straight Draw Trainer ===\n")

    while True:
        print("--- Double Gutshot ---")
        print("  [1] Flop — guaranteed    [2] Flop — random")
        print("  [3] Turn — guaranteed    [4] Turn — random")
        print("--- Open-Ended Straight Draw ---")
        print("  [5] Flop — guaranteed    [6] Flop — random")
        print("  [7] Turn — guaranteed    [8] Turn — random")
        print("--- OESD + Double Gutshot ---")
        print("  [9] Flop — guaranteed    [10] Flop — random")
        print("  [11] Turn — guaranteed   [12] Turn — random")
        print("  [q] Quit")

        choice = input("\nChoice: ").strip().lower()
        if choice == "q":
            print("Goodbye!")
            break
        if choice not in MODES:
            print("Invalid choice.\n")
            continue

        board_label, n, draw_type, guaranteed = MODES[choice]

        try:
            board = get_board(n, draw_type, guaranteed)
        except RuntimeError as e:
            print(f"Error: {e}\n")
            continue

        correct_data = get_correct(board, draw_type)

        print(f"\n--- {board_label} ({DRAW_LABELS[draw_type]}) ---")
        print(f"Board: {display_board(board)}\n")

        print("Enter all draw rank pairs (e.g. '57, T7') or 'none':")
        user_input = input("> ")
        user_pairs = parse_input(user_input)

        show_results(user_pairs, correct_data, draw_type)
        print("\n" + "=" * 40 + "\n")
