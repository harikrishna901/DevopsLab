import random

# 1. Setup the word list and pick a secret word
words = ["python", "coding", "laptop", "rocket", "banana"]
secret_word = random.choice(words)

guessed_letters = []
lives = 6

print("Welcome to Hangman!")

# 2. Main game loop
while lives > 0:
    # Build the current word display (e.g., "p _ t h _ n")
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
            
    print(f"\nWord: {display}")
    print(f"Lives left: {lives}")

    # Check if the player has won
    if "_" not in display:
        print("You win! Great job!")
        break

    # Get player input
    guess = input("Guess a letter: ").lower()

    # Check if the letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if the guess is wrong
    if guess not in secret_word:
        lives -= 1
        print("Wrong guess!")

# 3. Handle game over
if lives == 0:
    print(f"\nGame over! The word was: {secret_word}")
