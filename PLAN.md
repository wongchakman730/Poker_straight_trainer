# Poker Double Gutshot Trainer — Implementation Plan

## Problem Statement
Build a training app that quizzes the user on identifying double-gutshot straight draw combos given a poker board (flop or turn), provides detailed explanations, and supports both CLI and web interfaces.

## Requirements
1. Generate random flop (3 cards) or turn (4 cards) boards
2. Support two modes: guaranteed-DGS boards and fully random boards
3. Detect all double-gutshot hole card combos for a given board
4. Accept user input as rank pairs (e.g., `57`, `T7`)
5. Score the answer: show correct, missed, and wrong guesses
6. Detailed feedback: for each DGS combo, show the two straights and the two gap cards needed
7. Show rank-level combos + count of suited combos
8. CLI interface first, web interface later
9. Simple text card display: `[Ah] [Ks] [3d]`

## Definitions
- A standard deck has 52 cards, 13 ranks (A,2-9,T,J,Q,K), 4 suits
- There are 10 possible 5-card straight sequences: A-5, 2-6, 3-7, ..., T-A
- A gutshot = exactly 4 of 5 ranks of a straight are present (board + hole cards), 1 interior rank missing
- A double gutshot = exactly 2 distinct gutshot straights with different missing ranks, and the hand is NOT an open-ended straight draw
- Open-ended straight draw = 4 consecutive ranks where the missing card is on either end (not interior)

## Project Structure
```
poker_DGS/
├── poker/
│   ├── __init__.py
│   ├── cards.py          # Card, Deck, rank/suit representations
│   ├── straight.py       # Straight detection, gutshot/DGS logic
│   └── board.py          # Board generation (random, guaranteed-DGS)
├── cli/
│   ├── __init__.py
│   └── app.py            # CLI quiz loop
├── web/
│   ├── __init__.py
│   └── app.py            # Web interface (later)
├── tests/
│   ├── test_cards.py
│   ├── test_straight.py
│   ├── test_board.py
│   └── test_cli.py
├── main.py               # Entry point
└── PLAN.md
```

## Core Algorithm Flow
```
Board (3-4 cards)
    → Remaining deck (48-49 cards)
    → All 2-card combos from remaining deck
    → For each combo: check all 10 straight sequences
        → Count how many are gutshots (4 of 5 ranks present, 1 interior gap)
        → If exactly 2+ gutshots with distinct gap cards → DGS
    → Group results by rank pair, count suited combos
```

## Task Breakdown

### Task 1: Card and Deck primitives
- **Objective:** Build the `Card`, `Rank`, `Suit`, and `Deck` classes in `poker/cards.py`

### Task 2: Straight and double-gutshot detection
- **Objective:** Implement the core algorithm to detect all DGS combos for a given board in `poker/straight.py`

### Task 3: Board generation
- **Objective:** Generate random boards in two modes in `poker/board.py`

### Task 4: CLI quiz loop
- **Objective:** Build the interactive CLI training app in `cli/app.py` and `main.py`

### Task 5: Web interface
- **Objective:** Build a simple web UI using Flask in `web/app.py`
