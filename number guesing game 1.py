import random

secret_number = random.randint(1,100)

#step 2 start the game
print("welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100.")

# step 3 loop until the user guesses the number

while True:
    guess = int(input("enter your guess:  "))
    if guess <secret_number:
        print("Too low! Try again.")
        break
    elif guess > secret_number:
        print("Too high! Try again. ")
        break
    else:
        print("congratulations! you gues the number!")
        break