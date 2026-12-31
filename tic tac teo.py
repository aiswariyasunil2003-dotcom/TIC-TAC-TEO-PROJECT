def display_board(board):
    for row in board:
        print(row[0], "|", row[1], "|", row[2])
        print("-------------")


def check_winner(board):

    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2]:
            if board[i][0] != " ":
                return board[i][0]

    for i in range(3):
        if board[0][i] == board[1][i] == board[2][i]:
            if board[0][i] != " ":
                return board[0][i]

    if board[0][0] == board[1][1] == board[2][2]:
        if board[0][0] != " ":
            return board[0][0]

    if board[0][2] == board[1][1] == board[2][0]:
        if board[0][2] != " ":
            return board[0][2]

    return None


def play_game():

    board = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

    player = "X"

    while True:

        display_board(board)

        print("Player", player, "turn")

        position = int(input("Enter position (1-9): "))

        if position < 1 or position > 9:
            print("Invalid position")
            continue

        row = (position - 1) // 3
        col = (position - 1) % 3

        if board[row][col] != " ":
            print("Position already occupied")
            continue

        board[row][col] = player

        winner = check_winner(board)

        if winner != None:
            display_board(board)
            print("Player", winner, "Wins!")
            break

        if " " not in board[0] and " " not in board[1] and " " not in board[2]:
            display_board(board)
            print("Match Draw!")
            break

        if player == "X":
            player = "O"
        else:
            player = "X"


while True:

    print("WELCOME TO TIC TAC TOE GAME")

    play_game()

    again = input("Do you want to play again? yes/no: ")

    if again.lower() != "yes":
        print("Thank you for playing!")
        break