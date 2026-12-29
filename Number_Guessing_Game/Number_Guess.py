import random


def play_game():
    number = random.randint(1, 100)
    attempts = 0

    print("===== NUMBER GUESSING GAME =====")
    print("Guess a number between 1 and 100.")

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < number:
            print("Too Low!")
        elif guess > number:
            print("Too High!")
        else:
            print("Congratulations!")
            print("You guessed the number in", attempts, "attempts.")
            break


play_game()