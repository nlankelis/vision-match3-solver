import cv2
import numpy as np
import mss
import time
from pathlib import Path

# ====================== CONFIG ======================
# Change this to match your game window position and size
BOARD_LEFT = 463      # X position of top-left corner of the board
BOARD_TOP = 281      # Y position of top-left corner of the board
BOARD_WIDTH = 449     # Total width of the board (adjust!)
BOARD_HEIGHT = 577    # Total height of the board (adjust!) test

GRID_ROWS = 9
GRID_COLS = 7

# Path to templates folder
TEMPLATES_DIR = Path(__file__).parent.parent / "data/templates"

# Confidence threshold (0.0 to 1.0). Lower = more lenient
CONFIDENCE_THRESHOLD = 0.2
# ====================================================


def load_templates():
    """Load all template images from the templates folder."""
    templates = {}
    for file in TEMPLATES_DIR.glob("*.png"):
        name = file.stem  # filename without extension
        img = cv2.imread(str(file), cv2.IMREAD_COLOR)
        if img is not None:
            templates[name] = img
            print(f"Loaded template: {name}")
    return templates


def capture_board():
    """Capture the game board area."""
    with mss.mss() as sct:
        monitor = {
            "left": BOARD_LEFT,
            "top": BOARD_TOP,
            "width": BOARD_WIDTH,
            "height": BOARD_HEIGHT
        }
        img = np.array(sct.grab(monitor))
        # Convert from BGRA to BGR (remove alpha channel)
        return cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)


def detect_board(board_img, templates):
    """Detect which icon is in each cell of the board."""
    cell_width = BOARD_WIDTH // GRID_COLS
    cell_height = BOARD_HEIGHT // GRID_ROWS

    detected_grid = []

    for row in range(GRID_ROWS):
        row_data = []
        for col in range(GRID_COLS):
            # Extract this cell
            x1 = col * cell_width
            y1 = row * cell_height
            x2 = x1 + cell_width
            y2 = y1 + cell_height

            cell = board_img[y1:y2, x1:x2]

            # Try to match against all templates
            best_match = "unknown"
            best_score = 0.0

            for name, template in templates.items():
                # Resize template to match cell size if needed
                if template.shape[:2] != cell.shape[:2]:
                    template_resized = cv2.resize(template, (cell_width, cell_height))
                else:
                    template_resized = template

                # Template matching
                result = cv2.matchTemplate(cell, template_resized, cv2.TM_CCOEFF_NORMED)
                _, max_val, _, _ = cv2.minMaxLoc(result)

                if max_val > best_score:
                    best_score = max_val
                    best_match = name

            if best_score < CONFIDENCE_THRESHOLD:
                best_match = "unknown"

            row_data.append(best_match)
        detected_grid.append(row_data)

    return detected_grid


def print_board(grid):
    """Pretty print the detected board with correct colours."""
    COLOURS = {
        "blue_white":   "\033[96m",   # bright cyan
        "brown_pig":    "\033[33m",   # yellow/brown
        "green_leaf":   "\033[92m",   # bright green
        "purple_crystal":"\033[95m",  # bright magenta
        "yellow_chick": "\033[93m",   # bright yellow
    }

    print("\n" + "="*60)
    print("DETECTED BOARD:")
    print("="*60)

    for row in grid:
        cells = []
        for name in row:
            color = "\033[91m"
            for key, code in COLOURS.items():
                if key in name.lower():
                    color = code
                    break

            display_name = name[:8]
            cells.append(f"{color}{display_name:<8}\033[0m")

        print("  ".join(cells))

    print("="*60 + "\n")


def main():
    print("Loading templates...")
    templates = load_templates()

    if not templates:
        print("ERROR: No templates found in data/templates/")
        return

    print("\nCapturing board in 3 seconds... (switch to game window)")
    time.sleep(3)

    board_img = capture_board()

    print("Detecting icons...")
    grid = detect_board(board_img, templates)

    print_board(grid)

    # Optional: Save the captured board for debugging
    cv2.imwrite("debug_board.png", board_img)
    print("Saved debug_board.png for reference")


if __name__ == "__main__":
    main()