def display_board(board):
    print()
    print("-------------")
    for row in board:
        print("| " + " | ".join(row) + " |")
        print("-------------")


def check_winner(board, player):
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True

    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


def is_draw(board):
    return all(cell != " " for row in board for cell in row)


def play_game():
    board = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

    player = "X"

    print("===== TIC-TAC-TOE =====")
    print("Player 1 = X")
    print("Player 2 = O")

    while True:
        display_board(board)

        print(player, "turn")

        try:
            row = int(input("Enter row (1-3): ")) - 1
            col = int(input("Enter column (1-3): ")) - 1

            if row not in range(3) or col not in range(3):
                print("Invalid position!")
                continue

            if board[row][col] != " ":
                print("Position already occupied!")
                continue

            board[row][col] = player

        except ValueError:
            print("Please enter numbers only.")
            continue

        if check_winner(board, player):
            display_board(board)
            print("🎉 Player", player, "wins!")
            break

        if is_draw(board):
            display_board(board)
            print("Game Draw!")
            break

        player = "O" if player == "X" else "X"


play_game()