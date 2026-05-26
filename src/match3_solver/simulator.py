import numpy as np
from typing import List, Tuple, Set

# Emoji ID mapping
EMOJI_IDS = {
    "yellow_c": 0,
    "purple_c": 1,
    "brown_pi": 2,
    "green_le": 3,
    "blue_whi": 4,
}

def find_matches(board: np.ndarray) -> Set[Tuple[int, int]]:
    """Find all positions that are part of a match (3+ in a row or column)."""
    rows, cols = board.shape
    matches = set()

    # Check horizontal matches (rows)
    for r in range(rows):
        for c in range(cols - 2):
            if board[r, c] == board[r, c+1] == board[r, c+2] and board[r, c] != -1:
                matches.add((r, c))
                matches.add((r, c+1))
                matches.add((r, c+2))

    # Check vertical matches (columns)
    for c in range(cols):
        for r in range(rows - 2):
            if board[r, c] == board[r+1, c] == board[r+2, c] and board[r, c] != -1:
                matches.add((r, c))
                matches.add((r+1, c))
                matches.add((r+2, c))

    return matches


def remove_matches(board: np.ndarray, matches: Set[Tuple[int, int]]) -> np.ndarray:
    """Remove matched pieces (set to -1)."""
    for r, c in matches:
        board[r, c] = -1
    return board


def apply_gravity(board: np.ndarray) -> np.ndarray:
    """Apply gravity - pieces fall down to fill empty spaces."""
    rows, cols = board.shape

    for c in range(cols):
        # Get all non-empty pieces in this column
        column = [board[r, c] for r in range(rows) if board[r, c] != -1]

        # Fill from bottom (gravity pulls down)
        new_column = [-1] * (rows - len(column)) + column
        board[:, c] = new_column

    return board


def simulate_cascade(board: np.ndarray) -> Tuple[np.ndarray, int]:
    """
    Run full cascade simulation until no more matches.
    Returns final board and number of cascades.
    """
    cascade_count = 0
    current_board = board.copy()

    while True:
        matches = find_matches(current_board)
        if not matches:
            break

        current_board = remove_matches(current_board, matches)
        current_board = apply_gravity(current_board)
        cascade_count += 1

    return current_board, cascade_count


def board_to_string(board: np.ndarray) -> str:
    """Convert board to readable string for debugging."""
    emoji_names = {v: k for k, v in EMOJI_IDS.items()}
    result = []
    for row in board:
        row_str = " ".join(emoji_names.get(int(cell), "??")[:6] for cell in row)
        result.append(row_str)
    return "\n".join(result)