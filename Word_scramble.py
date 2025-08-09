import random  # Import the random module to generate random numbers

# List of words for the game to choose from
words = ['python', 'javascript', 'java', 'automation', 'pytest', 'guvi', 'selenium']

# Randomly select a word from the list
word = random.choice(words)

# Scramble the chosen word:
word_list = list(word)            # Convert the chosen word into a list of characters
random.shuffle(word_list)         # Shuffle the characters in place
scrambled = ''.join(word_list)    # Join the shuffled characters back into a string

# Set the number of allowed attempts for guessing
attempts = 3

# Print welcome messages and the scrambled word for the player
print("Welcome to Word Scramble!")
print("Try to guess the word.")
print(f"Scrambled word: {scrambled}")

# Game loop: Give the player up to 'attempts' chances to guess the word
for attempt in range(1, attempts + 1):
    # Prompt the player for their guess
    guess = input(f"Attempt {attempt}/{attempts}. Your guess: ")

    if guess == word:
        print("Congratulations! You guessed the word correctly.")
        break  # Exit the loop if the guess is right
    else:
        # If not correct, give feedback:
        if attempt < attempts:
            print("Incorrect guess. Try again!")         # Let them know to try again if attempts remain
        else:
            print(f"Game Over! The correct word was '{word}'.")  # Reveal the correct word if out of attempts
