import pyautogui
import time
import keyboard
import tkinter as tk

class LiveGridOverlay:
    def __init__(self):
        self.root = tk.Tk()
        self.root.attributes("-transparentcolor", "black")
        self.root.attributes("-topmost", True)
        self.root.overrideredirect(True)

        self.canvas = tk.Canvas(self.root, bg="black", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.top_left = None
        self.bottom_right = None
        self.rows = 9
        self.cols = 7

        self.update_overlay()

    def update_overlay(self):
        x, y = pyautogui.position()
        self.canvas.delete("all")

        if self.top_left is None:
            # Draw right angle (L-shape)
            self.canvas.create_line(x-40, y, x+40, y, fill="red", width=2)
            self.canvas.create_line(x, y-40, x, y+40, fill="red", width=2)
            self.canvas.create_text(x+55, y-15, text="TOP-LEFT", fill="yellow", font=("Arial", 11, "bold"))
        else:
            # Draw live grid
            width = x - self.top_left[0]
            height = y - self.top_left[1]

            if width > 50 and height > 50:
                cell_w = width // self.cols
                cell_h = height // self.rows

                # Vertical lines
                for i in range(self.cols + 1):
                    lx = self.top_left[0] + i * cell_w
                    self.canvas.create_line(lx, self.top_left[1], lx, y, fill="red", width=1)

                # Horizontal lines
                for i in range(self.rows + 1):
                    ly = self.top_left[1] + i * cell_h
                    self.canvas.create_line(self.top_left[0], ly, x, ly, fill="red", width=1)

                # Cell size text
                self.canvas.create_text(
                    self.top_left[0] + width//2,
                    self.top_left[1] + height//2 - 15,
                    text=f"{cell_w}×{cell_h}px",
                    fill="yellow",
                    font=("Arial", 13, "bold")
                )

        self.root.geometry(f"{pyautogui.size()[0]}x{pyautogui.size()[1]}+0+0")
        self.root.after(25, self.update_overlay)

    def set_top_left(self):
        x, y = pyautogui.position()
        self.top_left = (x, y)
        print(f"Top-Left set: {self.top_left}")

    def set_bottom_right(self):
        if self.top_left:
            x, y = pyautogui.position()
            self.bottom_right = (x, y)

            board_left = self.top_left[0]
            board_top = self.top_left[1]
            board_width = self.bottom_right[0] - self.top_left[0]
            board_height = self.bottom_right[1] - self.top_left[1]

            cell_w = board_width // 9
            cell_h = board_height // 7

            print("\n" + "="*55)
            print("COPY THESE LINES INTO detect_board.py:")
            print("="*55)
            print(f"BOARD_LEFT   = {board_left}")
            print(f"BOARD_TOP    = {board_top}")
            print(f"BOARD_WIDTH  = {board_width}")
            print(f"BOARD_HEIGHT = {board_height}")
            print("="*55)
            print(f"Each cell ≈ {cell_w} × {cell_h} pixels\n")
        else:
            print("Set top-left first (press 1)!")

    def run(self):
        print("=== LIVE GRID OVERLAY ===")
        print("[1] = Set Top-Left corner")
        print("[2] = Set Bottom-Right + Print BOARD_ values")
        print("[ESC] = Exit")

        keyboard.add_hotkey('1', self.set_top_left)
        keyboard.add_hotkey('2', self.set_bottom_right)
        keyboard.add_hotkey('esc', self.root.destroy)

        self.root.mainloop()


if __name__ == "__main__":
    overlay = LiveGridOverlay()
    overlay.run()