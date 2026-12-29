import random


class Board:
    def __init__(self):
        self.snakes = {
            14: 7,
            31: 9,
            47: 26,
            56: 53,
            78: 39,
            97: 75
        }

        self.ladders = {
            5: 19,
            9: 31,
            22: 42,
            28: 84,
            36: 57,
            51: 67,
            71: 91
        }

    def check_square(self, square):
        if square in self.snakes:
            return self.snakes[square]
        if square in self.ladders:
            return self.ladders[square]
        return square


class SnakeAndLadderGame:
    def __init__(self, players):
        self.board = Board()
        self.players = players
        self.positions = {player: 0 for player in players}
        self.current_player = 0

    def roll_dice(self):
        return random.randint(1, 6)

    def move_player(self, dice):
        player = self.players[self.current_player]
        position = self.positions[player]

        new_position = position + dice

        if new_position <= 100:
            new_position = self.board.check_square(new_position)
            self.positions[player] = new_position

        print(player, "rolled", dice, "and moved to", self.positions[player])

        if self.positions[player] == 100:
            print(player, "wins!")
            return True

        self.current_player = (self.current_player + 1) % len(self.players)
        return False

    def display_board(self):
        print("\nPlayer Positions:")
        for player, position in self.positions.items():
            print(player, ":", position)


# -------------------------------
# Start Game
# -------------------------------

game = SnakeAndLadderGame(["Player 1", "Player 2"])

print("Snake and Ladder Game")
print("---------------------")

while True:
    game.display_board()

    player = game.players[game.current_player]
    input(f"\n{player}'s turn. Press Enter to roll the dice...")

    dice = game.roll_dice()

    if game.move_player(dice):
        break 
    