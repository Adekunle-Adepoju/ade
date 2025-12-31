import random

secret_number = random.randint(1, 100)
while True:
    try:
        guess = float(input("Guess the number between 1 and 100: "))
        if guess > secret_number:
                print("Too high!")
        elif guess < secret_number:
                print("Too low!")
        elif guess == secret_number:
                print("Congratulations! You guessed the number.")
                break
    except ValueError:
        print("Please enter a valid number.")
