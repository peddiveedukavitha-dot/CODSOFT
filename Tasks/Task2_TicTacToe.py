import random

board = [" " for _ in range(9)]

def print_board():
    print()
    print(board[0] + "|" + board[1] + "|" + board[2])
    print("-+-+-")
    print(board[3] + "|" + board[4] + "|" + board[5])
    print("-+-+-")
    print(board[6] + "|" + board[7] + "|" + board[8])
    print()

def check_winner(player):
    wins = [(0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)]
    for combo in wins:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == player:
            return True
    return False

def is_full():
    return " " not in board

def player_move():
    move = int(input("Enter position (1-9): ")) - 1
    if board[move] == " ":
        board[move] = "X"
    else:
        print("Invalid move! Try again.")
        player_move()

def ai_move():
    empty = [i for i in range(9) if board[i] == " "]
    move = random.choice(empty)
    board[move] = "O"

print("Welcome to Tic Tac Toe!")
print("You are X, AI is O")
print_board()

while True:
    player_move()
    print_board()
    if check_winner("X"):
        print("You Win! 🎉")
        break
    if is_full():
        print("It's a Draw!")
        break

    ai_move()
    print_board()
    if check_winner("O"):
        print("AI Wins! 🤖")
        break
    if is_full():
        print("It's a Draw!")
        break
