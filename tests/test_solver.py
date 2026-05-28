import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from src.match3_solver.solver import evaluate_cascade_result

# Example: A move that caused 4 cascades
cascade_results = [
    [3, 3],     # Cascade 1
    [4],        # Cascade 2
    [5],        # Cascade 3
    [3]        # Cascade 4
]

result = evaluate_cascade_result(cascade_results)

print("Total Score:", result.total_score)
for c in result.cascades:
    print(c)