"""
Number guessing game.
The computer picks an integer from 1 to 100 and the user has 5 guesses.
"""
from random import randint

secret = randint(1, 100)
guesses = 0
won = False

print("I'm thinking of a number from 1 to 100. You have 5 guesses.")

while guesses < 5:
    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("That wasn't a whole number, try again.")
        continue
    guesses += 1

    if guess == secret:
        won = True
        break
    elif guess < secret:
        print("Too low!")
    else:
        print("Too high!")

if won:
    print(f"Well done! You got it in {guesses} guesses.")
else:
    print(f"Game over. The number was {secret}.")
