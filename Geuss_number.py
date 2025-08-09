import random  # Import the random module to generate random numbers

# Generate a random integer between 1 and 100
secret_number = random.randint(1, 100)

# Maximum number of attempts allowed
max_attempts = 10

# Welcome messages
print("Welcome to Guess the Number game!")
print("I'm thinking of a number between 1 and 100.")

# Loop through the number of allowed attempts
for attempt in range(1, max_attempts + 1):
        # Ask the player for their guess and convert input to integer
    guess = int(input(f"Attempt {attempt}: Enter your guess: "))

    # Check if the guess is too high
    if guess > secret_number:
        print("Too high! Try again.")

    # Check if the guess is too low
    elif guess < secret_number:
        print("Too low! Try again.")
    # Correct guess
    else:
        print(f"Congrats! You guessed the secret number {secret_number} in {attempt} attempts.")
        break  # Exit the loop since the game is won

# Runs only if the for loop completes without a break (player didn't guess correctly)
else:
    print(f"Sorry, you used all {max_attempts} attempts. The secret number was {secret_number}.")
