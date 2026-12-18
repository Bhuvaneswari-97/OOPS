
import random

class Hangman:

    def __init__(self):
        self.words = ["CASA", "CARRO", "MONO", "PYTHON",
                      "DJANGO", "LOGIC", "UNITTESTING"]

        self.word_to_guess = random.choice(self.words)
        self.failed_attempts = 0
        self.max_attempts = 6

        self.game_progress = ["_"] * len(self.word_to_guess)

        self.hangman_stages = [
            """
             -----
             |   |
                 |
                 |
                 |
            =========
            """,
            """
             -----
             |   |
             O   |
                 |
                 |
            =========
            """,
            """
             -----
             |   |
             O   |
             |   |
                 |
            =========
            """,
            """
             -----
             |   |
             O   |
            /|   |
                 |
            =========
            """,
            """
             -----
             |   |
             O   |
            /|\\  |
                 |
            =========
            """,
            """
             -----
             |   |
             O   |
            /|\\  |
            /    |
            =========
            """,
            """
             -----
             |   |
             O   |
            /|\\  |
            / \\  |
            =========
            """
        ]

    def find_indexes(self, letter):
        indexes = []

        for i in range(len(self.word_to_guess)):
            if self.word_to_guess[i] == letter:
                indexes.append(i)

        return indexes

    def is_invalid_letter(self, user_input):
        return len(user_input) != 1 or not user_input.isalpha()

    def print_game_status(self):
        print(self.hangman_stages[self.failed_attempts])

        print("Word:", " ".join(self.game_progress))
        print("Attempts left:",
              self.max_attempts - self.failed_attempts)

    def update_progress(self, letter, indexes):
        for index in indexes:
            self.game_progress[index] = letter

    def get_user_input(self):
        return input("Please type a letter: ").upper().strip()

    def play(self):
        guessed_letters = []

        print("===== WELCOME TO HANGMAN GAME =====")

        while self.failed_attempts < self.max_attempts:

            self.print_game_status()

            user_input = self.get_user_input()

            if self.is_invalid_letter(user_input):
                print("Invalid input! Enter only one letter.")
                continue

            if user_input in guessed_letters:
                print("You already guessed this letter!")
                continue

            guessed_letters.append(user_input)

            indexes = self.find_indexes(user_input)

            if indexes:
                self.update_progress(user_input, indexes)
                print("Correct guess!")
            else:
                self.failed_attempts += 1
                print("Wrong guess!")

            if "_" not in self.game_progress:
                print("\nCongratulations! You guessed the word!")
                print("Correct word:", self.word_to_guess)
                return

        self.print_game_status()
        print("\nGame Over!")
        print("The correct word was:", self.word_to_guess)


# Creating object
game = Hangman()

# Starting the game
game.play()
