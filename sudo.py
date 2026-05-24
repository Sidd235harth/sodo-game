def print_board(board):
    """Prints the Sudoku board with visual grid separators."""
    for i in range(len(board)):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - - -")

        for j in range(len(board[0])):
            if j % 3 == 0 and j != 0:
                print(" | ", end="")

            if j == 8:
                print(board[i][j])
            else:
                print(f"{board[i][j]} ", end="")


def is_valid(board, num, pos):
    """Checks if placing 'num' at position 'pos' (row, col) is valid."""
    row, col = pos

    # 1. Check row
    for j in range(len(board[0])):
        if board[row][j] == num and col != j:
            return False

    # 2. Check column
    for i in range(len(board)):
        if board[i][col] == num and row != i:
            return False

    # 3. Check 3x3 box
    box_x = col // 3
    box_y = row // 3

    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False

    return True


def find_empty(board):
    """Finds an empty cell (represented by 0) in the board."""
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] == 0:
                return i, j  # returns row, col
    return None


def solve(board):
    """Solves the Sudoku board using backtracking."""
    find = find_empty(board)
    if not find:
        return True  # Puzzle solved
    else:
        row, col = find

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            if solve(board):
                return True

            # Backtrack if the number doesn't lead to a solution
            board[row][col] = 0

    return False


# --- Example Execution ---
if __name__ == "__main__":
    # Example Sudoku board (0 represents empty cells)
    sudoku_board = [
        [5, 3, 0, 0, 7, 8, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]

    print("Original Sudoku board:")
    print_board(sudoku_board)
    print("\nSolving...\n")
    
    if solve(sudoku_board):
        print("Solved Sudoku board:")
        print_board(sudoku_board)
    else:
        print("No solution exists for this puzzle.")