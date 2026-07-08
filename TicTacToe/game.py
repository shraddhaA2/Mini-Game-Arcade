import random

board = [""] * 9

WINNING_COMBINATIONS = [
    [0,1,2],
    [3,4,5],
    [6,7,8],
    [0,3,6],
    [1,4,7],
    [2,5,8],
    [0,4,8],
    [2,4,6]
]


def reset_game():
    global board
    board = [""] * 9


def check_winner(player):
    for combo in WINNING_COMBINATIONS:
        if all(board[i] == player for i in combo):
            return True
    return False


def board_full():
    return "" not in board


def computer_move():
    empty = [i for i in range(9) if board[i] == ""]

    if empty:
        move = random.choice(empty)
        board[move] = "O"


def play(index):

    if board[index] != "":
        return {
            "board": board,
            "status": "Invalid Move"
        }

    board[index] = "X"

    if check_winner("X"):
        return {
            "board": board,
            "status": "You Win!"
        }

    if board_full():
        return {
            "board": board,
            "status": "Draw"
        }

    computer_move()

    if check_winner("O"):
        return {
            "board": board,
            "status": "Computer Wins!"
        }

    if board_full():
        return {
            "board": board,
            "status": "Draw"
        }

    return {
        "board": board,
        "status": "Continue"
    }