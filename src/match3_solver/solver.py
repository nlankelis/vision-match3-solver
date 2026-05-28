from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class EvaluationResult:
    """Result of evaluating a move after full cascade simulation."""
    total_score: float
    cascades: List[Dict[str, Any]]


def get_base_value(match_size: int) -> int:
    """Base score for a match based on its size."""
    if match_size == 3:
        return 30
    elif match_size == 4:
        return 48
    elif match_size >= 5:
        return 70
    return 0


def get_combo_multiplier(combo_level: int) -> float:
    """
    Multiplier based on the current combo count (running total of matches removed).
    Uses your measured data. First multiplier bonus starts at 3x combo.
    """
    if combo_level <= 2:
        return 1.0
    elif combo_level == 3:
        return 1.13
    elif combo_level == 4:
        return 1.30
    elif combo_level == 5:
        return 1.50
    elif combo_level == 6:
        return 1.60
    elif combo_level == 7:
        return 1.73
    elif combo_level == 8:
        return 2.00
    elif combo_level == 9:
        return 2.30
    elif combo_level == 10:
        return 2.63
    else:
        # Conservative extension for very high combos
        return 2.63 + (combo_level - 10) * 0.20


def evaluate_cascade_result(cascade_results: List[List[int]]) -> EvaluationResult:
    """
    Evaluates a move using a running combo counter.

    Every individual match increases the combo counter by 1,
    even if multiple matches happen in the same gravity cycle.
    """
    total_score = 0.0
    cascade_details: List[Dict[str, Any]] = []
    combo_counter = 0

    for cascade_idx, matches in enumerate(cascade_results, start=1):
        cascade_score = 0.0
        match_details = []

        for size in matches:
            combo_counter += 1
            base = get_base_value(size)
            multiplier = get_combo_multiplier(combo_counter)
            score = base * multiplier

            total_score += score
            cascade_score += score

            match_details.append({
                "match_size": size,
                "combo_level": combo_counter,
                "base_value": base,
                "multiplier": round(multiplier, 2),
                "score": round(score, 2)
            })

        cascade_details.append({
            "gravity_cycle": cascade_idx,
            "matches_in_this_cycle": matches,
            "matches": match_details,
            "cycle_total_score": round(cascade_score, 2)
        })

    return EvaluationResult(
        total_score=round(total_score, 2),
        cascades=cascade_details
    )


# =============================================================================
# MOVE GENERATION
# =============================================================================

import numpy as np


@dataclass(frozen=True)
class Move:
    """
    Represents a single adjacent swap on the board.
    Positions are stored as (row, col).
    """
    r1: int
    c1: int
    r2: int
    c2: int

    def __repr__(self):
        return f"Move(({self.r1},{self.c1}) ↔ ({self.r2},{self.c2}))"


def get_all_valid_moves(board: np.ndarray) -> List[Move]:
    """
    Returns all possible legal adjacent swaps on the board.

    Only horizontal and vertical neighbors are considered.
    We generate each swap only once (by only looking right and down).
    Empty cells (-1) are not allowed to be swapped.
    """
    rows, cols = board.shape
    moves: List[Move] = []

    for r in range(rows):
        for c in range(cols):
            if board[r, c] == -1:
                continue

            # Try swapping with the cell to the right
            if c + 1 < cols and board[r, c + 1] != -1:
                moves.append(Move(r, c, r, c + 1))

            # Try swapping with the cell below
            if r + 1 < rows and board[r + 1, c] != -1:
                moves.append(Move(r, c, r + 1, c))

    return moves


def apply_swap(board: np.ndarray, move: Move) -> np.ndarray:
    """
    Returns a new board with the two positions in the Move swapped.
    Does not modify the original board.
    """
    new_board = board.copy()
    new_board[move.r1, move.c1], new_board[move.r2, move.c2] = (
        new_board[move.r2, move.c2],
        new_board[move.r1, move.c1],
    )
    return new_board
