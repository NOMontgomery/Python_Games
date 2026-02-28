import random

def get_board(board):
    for index, row in enumerate(board):
        row_str = ""
        for row_position, value in enumerate(row):
            row_str += value
            if row_position != len(row) - 1:
                row_str += " | "
        print(row_str)
        if index != len(board) - 1:
            print("________")

# def get_turn(turn,board):


def get_turn(turn, board):
    while True:
        row = int(input("row:int"))
        col = int(input("col:int"))
        print(row, col)
        if row <  1 or row > len(board):
            print("Invalid move must row and col should between 1-3")
        elif col < 1 or col > len(board[row-1]):
            print("invaild move must enter 1-3")
        elif board[row-1][col-1] != " ":
            print(F'this space already has a {board[row-1][col-1]} here' )
        else:
            break
    board[row-1][col-1] = turn


def cpu_move(turn, board, user_input=""):
    stop = 0
    while True:
        row = random.choice(range(1, 4))
        col = random.choice(range(1, 4))
        if board[row - 1][col - 1] != " ":
            print(F'CPU pick a space already used by {board[row-1][col-1]}')
            stop += 1
            if stop == 10:
                break
        else:
            break
    board[row - 1][col - 1] = turn


def check_win(board, turn):
    lines = [
        [(0,0), (0,1), (0,2)],
        [(1,0), (1,1), (1,2)],
        [(2,0), (2,1), (2,2)],
        [(0,0), (1,0), (2,0)],
        [(0,1), (1,1), (2,1)],
        [(0,2), (1,2), (2,2)],
        [(0,0), (1,1), (2,2)],
        [(0,2), (1,1), (2,0)]
    ]
    for line in lines:
        win = True
        for pos in line:
            row, col = pos
            if board[row][col] != turn:
                win = False
                break

        if win:
            return True

    return False


board = [
    [" "," "," "],
    [" "," "," "],
    [" "," "," "]
]
turn = "X"
player_two_turn = "O"
cpu_turn = "O"
turn_number = 0
player_two_turn = 1
get_board(board)
exit_message = ""
while True:
    user_input = (input("How many player 1 or 2:  or type quit to leave ").lower())
    if user_input == "quit":
        how_many_players = ""
        exit_message = "Thank you for playing"
        break

    if user_input == "test":
        how_many_players = 3
        break

    try:
        how_many_players = int(user_input)
        if how_many_players > 2:
            print("There can only be 2 player try again")
            continue
        else:

            break
    except ValueError:
        print("please enter 1, 2, or quit")

while turn_number < 9:
    if how_many_players ==3:
        print(f'It is player {turn} turn. please select a move')
        cpu_move(turn, board, user_input)
        get_board(board)
        # turn_number += 1
        print("CPU turn")
        winner = check_win(board, turn)
        winner_2 = check_win(board, cpu_turn)
        if winner:
            break

        if winner_2:
            break

        if turn_number == 8:
            break

        print(f'It is player {cpu_turn} turn. please select a move')
        cpu_move(cpu_turn, board, user_input)
        print(turn_number)
        turn_number += 1


    if how_many_players == "":
        break
    if how_many_players == 1:
        print(f'It is player {turn} turn. please select a move')
        get_turn(turn, board)
        get_board(board)
        turn_number += 1
        print("CPU turn")
        winner = check_win(board, turn)
        if winner:
            break

        if turn == "X":
            turn = "O"
            cpu_move(turn, board)
            turn_number += 1
            print(turn_number)
            get_board(board)
        if turn == "O":
            turn = "X"
    if how_many_players == 2:
        print(f'It is player {turn} turn. please select a move')
        get_turn(turn, board)
        get_board(board)
        winner = check_win(board, turn)
        if winner:
            break
        if turn == "X":
            turn = "O"
        else:
            turn = "X"
        turn_number += 1
if exit_message == "Thank you for playing":
    print(exit_message)
elif winner:
    print("The winnner was", turn)
elif winner_2:
    print("The winnner was", cpu_turn)
elif turn_number == 9:
    print("Tied games")
# else:
#     print("The winnner was", turn)