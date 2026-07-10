import random

# ==============================
# HANGMAN GAME
# CodeAlpha Python Internship
# ==============================

words = [
    "python",
    "computer",
    "programming",
    "banana",
    "laptop",
    "keyboard",
    "developer",
    "internet",
    "software",
    "orange"
]

def play_game():
    word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_attempts = 6

    print("\n" + "=" * 50)
    print("         WELCOME TO HANGMAN GAME")
    print("=" * 50)

    while wrong_guesses < max_attempts:

        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord :", display_word)
        print("Wrong Attempts Left :", max_attempts - wrong_guesses)
        print("Guessed Letters :", " ".join(guessed_letters))

        if "_" not in display_word:
            print("\nCongratulations!")
            print("You guessed the word successfully.")
            print("Correct Word :", word)
            return

        guess = input("\nEnter a letter : ").lower()

        if len(guess) != 1:
            print("Please enter only ONE letter.")
            continue

        if not guess.isalpha():
            print("Only alphabets are allowed.")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct Guess!")
        else:
            wrong_guesses += 1
            print("Wrong Guess!")

    print("\nGame Over!")
    print("The correct word was :", word)


# ==========================
# Main Program
# ==========================

while True:

    print("\n")
    print("=" * 50)
    print("         PYTHON HANGMAN GAME")
    print("=" * 50)
    print("1. Start Game")
    print("2. Exit")

    choice = input("\nEnter your choice : ")

    if choice == "1":
        play_game()

        again = input("\nDo you want to play again? (yes/no) : ").lower()

        if again != "yes":
            print("\nThank you for playing!")
            break

    elif choice == "2":
        print("\nThank you!")
        break

    else:
        print("\nInvalid Choice! Please try again.")
