# Tic-Tac-Toe (XO) with Unbeatable AI
# Run: python xo_ai.py

import math
import random

HUMAN, AI = "X", "O"   # You can swap if you like
EMPTY = " "

def new_board():
    return [EMPTY]*9

def print_board(b):
    rows = [" | ".join(b[i:i+3]) for i in range(0, 9, 3)]
    line = "\n---------\n"
    print("\n" + line.join(rows) + "\n")

def winner(b):
    lines = [
        (0,1,2),(3,4,5),(6,7,8), # rows
        (0,3,6),(1,4,7),(2,5,8), # cols
        (0,4,8),(2,4,6)          # diags
    ]
    for a,c,d in lines:
        if b[a] == b[c] == b[d] != EMPTY:
            return b[a]
    if EMPTY not in b:
        return "DRAW"
    return None

def moves(b):
    return [i for i,v in enumerate(b) if v == EMPTY]

def make_move(b, idx, player):
    nb = b[:]
    nb[idx] = player
    return nb

def score_terminal(res, depth):
    if res == AI:
        return 10 - depth
    elif res == HUMAN:
        return depth - 10
    else:
        return 0

def minimax(b, player, depth=0, alpha=-math.inf, beta=math.inf):
    res = winner(b)
    if res is not None:
        return score_terminal(res, depth), None

    if player == AI:
        best_val, best_move = -math.inf, None
        for m in moves(b):
            val, _ = minimax(make_move(b, m, AI), HUMAN, depth+1, alpha, beta)
            if val > best_val:
                best_val, best_move = val, m
            alpha = max(alpha, val)
            if beta <= alpha:
                break
        return best_val, best_move
    else:
        best_val, best_move = math.inf, None
        for m in moves(b):
            val, _ = minimax(make_move(b, m, HUMAN), AI, depth+1, alpha, beta)
            if val < best_val:
                best_val, best_move = val, m
            beta = min(beta, val)
            if beta <= alpha:
                break
        return best_val, best_move

def human_turn(b):
    legal = moves(b)
    while True:
        try:
            pos = int(input("Your move (1-9): ")) - 1
            if pos in legal:
                return pos
            print("Invalid move. Choose an empty cell.")
        except ValueError:
            print("Please enter a number 1-9.")

def ai_turn(b):
    # If first move and center is free, take it (speed-up)
    if b.count(EMPTY) == 9:
        return random.choice([0,2,6,8])  # corners for variety
    _, m = minimax(b, AI)
    return m

def choose_symbols():
    global HUMAN, AI
    choice = input("Do you want to be X or O? (X goes first) [X/O]: ").strip().upper()
    if choice == "O":
        HUMAN, AI = "O", "X"
    else:
        HUMAN, AI = "X", "O"
    print(f"You are {HUMAN}, AI is {AI}.")

def main():
    print("=== Tic-Tac-Toe (XO) — Unbeatable AI ===")
    print("Positions:\n 1 | 2 | 3\n ---------\n 4 | 5 | 6\n ---------\n 7 | 8 | 9\n")
    while True:
        choose_symbols()
        b = new_board()
        current = "X"  # X always starts
        print_board(b)
        while True:
            if current == HUMAN:
                pos = human_turn(b)
                b = make_move(b, pos, HUMAN)
            else:
                print("AI is thinking...")
                pos = ai_turn(b)
                b = make_move(b, pos, AI)
                print(f"AI played at {pos+1}")
            print_board(b)

            res = winner(b)
            if res is not None:
                if res == "DRAW":
                    print("It's a draw!")
                elif res == HUMAN:
                    print("You win! 🎉")
                else:
                    print("AI wins! 🤖")
                break
            current = AI if current == HUMAN else HUMAN

        again = input("Play again? [y/N]: ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()
