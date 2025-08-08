import random

# ASCII Art for hangman stages
hangman_pics = [
    """
     +---+
     |   |
         |
         |
         |
         |
    ========""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    ========""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    ========""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    ========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    ========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    ========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    ========"""
]

# List of words
words = ['apple', 'banana', 'cherry', 'grapes', 'orange']
word = random.choice(words)
word_letters = set(word)
guessed_letters = set()
attempts = 0  # will index hangman_pics

print("Welcome to Hangman!")

while attempts < len(hangman_pics) - 1 and word_letters:
    print(hangman_pics[attempts])

    # Display guessed letters
    display_word = [letter if letter in guessed_letters else '_' for letter in word]
    print("Word:", ' '.join(display_word))
    print("Guessed letters:", ' '.join(sorted(guessed_letters)))

    # Input
    guess = input("Guess a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("Enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that.")
        continue

    guessed_letters.add(guess)

    if guess in word_letters:
        word_letters.remove(guess)
        print("Correct!")
    else:
        attempts += 1
        print("Wrong!")

# Final result
if not word_letters:
    print(hangman_pics[attempts])
    print("Congratulations! You guessed the word:", word)
else:
    print(hangman_pics[attempts])
    print("Game Over! The word was:", word)
    