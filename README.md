# Sudoku Solver (Backtracking Algorithm)

A lightweight Python-based Sudoku solver that utilizes a classic **backtracking algorithm** to efficiently solve any valid 9x9 Sudoku puzzle. The project includes a visual terminal renderer to display the board before and after the solving process.

## 🚀 Features
* **Backtracking Engine:** Recursively searches for the correct solution and efficiently backtracks when hitting a dead end.
* **Formatted Console Output:** Displays the board using standard Sudoku grids (`|` and `-` separators) for clear readability.
* **Lightweight:** Pure Python implementation with zero third-party dependencies required.

---

## 🛠️ How It Works

The solver works by automating the exact process a human would use, but at a massive scale:
1. **Find Empty:** Scans the board for an empty cell (represented by `0`).
2. **Validate:** Plucks a number from 1 to 9 and verifies if it complies with standard Sudoku rules:
   * Unique in its **row**.
   * Unique in its **column**.
   * Unique within its **3x3 sub-grid**.
3. **Recursion & Backtrack:** If a placement is valid, it moves to the next empty cell. If a dead-end is reached (no numbers fit), it resets the current cell back to `0` and backtracks to the previous cell to try a different number.
