import time
import random

def draw_board(w=20, h=10, snake=[(5, 5)], food=(3, 3)):
    grid = [[" "]*w for _ in range(h)]
    for r, c in snake:
        grid[r][c] = "O"
    fr, fc = food
    grid[fr][fc] = "*"
    for row in grid:
        print("|" + "".join(row) + "|")

def main():
    print("Terminal Snake game initialized. Tick interval: 500ms.")
    draw_board()

if __name__ == "__main__":
    main()
