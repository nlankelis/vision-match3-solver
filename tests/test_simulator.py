import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

import numpy as np
from src.match3_solver.simulator import simulate_cascade, board_to_string, find_matches

def generate_random_board(rows=9, cols=7, num_types=5):
    """Generate a random board."""
    return np.random.randint(0, num_types, size=(rows, cols))

def run_test_scenario(name, board):
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print('='*60)
    print("\nORIGINAL BOARD:")
    print(board_to_string(board))

    matches = find_matches(board)
    print(f"\nInitial matches: {len(matches)} positions")

    final_board, cascades = simulate_cascade(board)
    print(f"\nTotal cascades: {cascades}")
    print("\nFINAL BOARD:")
    print(board_to_string(final_board))
    print('='*60)

# Test 1: Random board
print("\n" + "#"*60)
print("RUNNING RANDOM BOARD TESTS")
print("#"*60)

random_board = generate_random_board()
run_test_scenario(f"Random Board #1", random_board)

# Test 2: Board with obvious matches
print("\n" + "#"*60)
print("RUNNING CONTROLLED TESTS")
print("#"*60)

# Board with horizontal match
horizontal_match = np.array([
    [0, 0, 0, 0, 0, 3, 4],
    [1, 2, 3, 4, 0, 1, 2],
    [3, 4, 0, 1, 2, 3, 4],
    [0, 1, 2, 3, 4, 0, 1],
    [2, 3, 4, 0, 1, 2, 3],
    [4, 0, 1, 2, 3, 4, 0],
    [1, 2, 3, 4, 0, 1, 2],
    [3, 4, 0, 1, 2, 3, 4],
    [0, 1, 1, 1, 4, 0, 1],
])

run_test_scenario("Horizontal Match Test", horizontal_match)

print("\nALL TESTS COMPLETE")