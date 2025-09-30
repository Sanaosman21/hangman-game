import random

# Predefined list of 5 words
word_list = ["apple", "banana", "grape", "orange", "melon"]

# Randomly select a word from the list
secret_word = random.choice(word_list)

# To store the letters guessed by the player
guessed_letters = []

# Number of allowed incorrect guesses
max_incorrect_guesses = 6
incorrect_guesses = 0

print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print(f"You have {max_incorrect_guesses} incorrect guesses allowed.\n")

# Game loop
while incorrect_guesses < max_incorrect_guesses:
    # Show current progress
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"
    print("Word:", " ".join(display_word))

    # Check if won
    if "_" not in display_word:
        print("Congratulations! You guessed the word correctly!")
        break

    # Get player's guess
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabetical letter.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter. Try another one.\n")
        continue

    guessed_letters.append(guess)

    if guess not in secret_word:
        incorrect_guesses += 1
        print(f"Wrong guess! You have {max_incorrect_guesses - incorrect_guesses} tries left.\n")
    else:
        print("Good guess!\n")

if incorrect_guesses == max_incorrect_guesses:
    print(f"Game Over! The word was '{secret_word}'. Better luck next time!")
