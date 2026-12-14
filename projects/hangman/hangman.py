
import random


def load_words(path):
    with open(path, "r") as file:
        words = file.read().splitlines()

    valid_words = []

    for word in words:
        word = word.strip().lower()

        if word.isalpha():
            valid_words.append(word)

    return valid_words


stages = [
    """
     +---+
     |   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]


def display_word(random_word, guessed_word):
    for letter in random_word:
        if letter in guessed_word:
            print(letter, end='')
        else:
            print('_', end='')

    print()


def guess(random_word):
    unique_letters = set(random_word)
    guessed_word = set()

    wrong_tries = 0
    true_tries = 0

    print(stages[0])
    display_word(random_word, guessed_word)

    while wrong_tries < 6 and true_tries < len(unique_letters):

        letter = input('Guess a letter: ').strip().lower()

        # Validate input
        if not letter.isalpha() or len(letter) != 1:
            print("Please enter a single alphabetic letter.")
            continue

        # Prevent duplicate guesses
        if letter in guessed_word:
            print("You already guessed that letter!")
            continue

        guessed_word.add(letter)

        # Correct guess
        if letter in unique_letters:
            true_tries += 1
            print("Correct!")
        else:
            wrong_tries += 1
            print("Incorrect!")

        # Display updated game state
        print(stages[wrong_tries])
        display_word(random_word, guessed_word)

    # Game result
    if true_tries == len(unique_letters):
        print("You Won!")
    else:
        print("You Lose!")
        print(f"The word was: {random_word}")


def main():
    words = load_words("data/words.txt")

    if not words:
        print("No valid words found!")
        return

    random_word = random.choice(words)

    guess(random_word)


if __name__ == "__main__":
    main()
