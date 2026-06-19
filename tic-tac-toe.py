# CODSOFT AI Internship - Task 2
# Tic-Tac-Toe AI using Minimax Algorithm

import math

# Display board
def print_board(board):
    print()
    for i in range(3):
        print(" | ".join(board[i * 3:(i + 1) * 3]))
        if i < 2:
            print("-" * 9)
    print()

# Check winner
def check_winner(board, player):
    win_conditions = [
        [0,1,2],[3,4,5],[6,7,8],  # rows
        [0,3,6],[1,4,7],[2,5,8],  # columns
        [0,4,8],[2,4,6]           # diagonals
    ]

    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True

    return False

# Check draw
def is_draw(board):
    return ' ' not in board

# Minimax Algorithm
def minimax(board, depth, is_maximizing):

    if check_winner(board, 'O'):
        return 10 - depth

    if check_winner(board, 'X'):
        return depth - 10

    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'

                score = minimax(board, depth + 1, False)

                board[i] = ' '

                best_score = max(best_score, score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'

                score = minimax(board, depth + 1, True)

                board[i] = ' '

                best_score = min(best_score, score)

        return best_score

# AI chooses best move
def ai_move(board):

    best_score = -math.inf
    move = -1

    for i in range(9):
        if board[i] == ' ':

            board[i] = 'O'

            score = minimax(board, 0, False)

            board[i] = ' '

            if score > best_score:
                best_score = score
                move = i

    board[move] = 'O'

# Human move
def human_move(board):

    while True:
        try:
            move = int(input("Enter position (1-9): ")) - 1

            if move < 0 or move > 8:
                print("Invalid position! Choose 1-9.")
                continue

            if board[move] != ' ':
                print("Position already occupied!")
                continue

            board[move] = 'X'
            break

        except ValueError:
            print("Please enter a valid number.")

# Show positions
def show_positions():
    print()
    print("Board Positions:")
    print("1 | 2 | 3")
    print("---------")
    print("4 | 5 | 6")
    print("---------")
    print("7 | 8 | 9")
    print()

# Main Game
def main():

    board = [' '] * 9

    print("=" * 40)
    print("      TIC-TAC-TOE AI")
    print("=" * 40)

    print("You = X")
    print("AI  = O")

    show_positions()

    while True:

        print_board(board)

        # Human turn
        human_move(board)

        if check_winner(board, 'X'):
            print_board(board)
            print("🎉 Congratulations! You win!")
            break

        if is_draw(board):
            print_board(board)
            print("🤝 It's a Draw!")
            break

        # AI turn
        print("AI is thinking...")

        ai_move(board)

        if check_winner(board, 'O'):
            print_board(board)
            print("🤖 AI Wins!")
            break

        if is_draw(board):
            print_board(board)
            print("🤝 It's a Draw!")
            break


if __name__ == "__main__":
    main()