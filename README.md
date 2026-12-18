# Hangman Game Using Python OOP

## Project Description
The Hangman Game is a beginner-level Python project developed using Object-Oriented Programming (OOP) concepts.

In this game, the computer randomly selects a word from a predefined list. The player must guess the hidden word by entering one letter at a time.

If the guessed letter is correct, it will be displayed in the correct position. If the guessed letter is incorrect, the number of failed attempts increases. The player wins by guessing the complete word before running out of attempts.

## Objectives
- To understand Object-Oriented Programming concepts in Python.
- To learn how to create classes and objects.
- To understand attributes and methods.
- To implement loops and conditional statements.
- To practice user input validation.
- To develop basic game logic.

## Technologies Used
- Python 3
- Random Module
- VS Code

## OOP Concepts Used

**1. Class:**  
A class named `Hangman` is created to manage the entire game.

**2. Object:**  
An object is created from the Hangman class to start and control the game.

**3. Attributes:**
- `word_to_guess` – Stores the randomly selected word.
- `failed_attempts` – Counts incorrect guesses.
- `game_progress` – Stores the correctly guessed letters and underscores.

**4. Methods:**
- `find_indexes()` – Finds the positions of a guessed letter.
- `is_invalid_letter()` – Validates user input.
- `print_game_status()` – Displays the current game status.
- `update_progress()` – Updates correctly guessed letters.
- `get_user_input()` – Accepts a letter from the player.
- `play()` – Controls the complete game.

## Game Rules
1. The computer randomly selects a hidden word.
2. The player must enter one letter at a time.
3. Correct guesses reveal the letter.
4. Incorrect guesses increase failed attempts.
5. The player wins by guessing the complete word.
6. The game ends when the player wins or reaches the maximum number of attempts.

## How to Run the Project

**Step 1:** Install Python 3.

**Step 2:** Open the project in VS Code.

**Step 3:** Save the Python file as `hangman.py`.

**Step 4:** Open the terminal.

**Step 5:** Run the following command:

```bash
python hangman.py
```

## Sample Output

```text
========== HANGMAN GAME ==========

Guess the word:
_ _ _ _ _ _

Please type a letter: P

P _ _ _ _ _

Please type a letter: Y

P Y _ _ _ _

Congratulations! You guessed the word!

You Win!
```

## Future Enhancements
- Add a hint system.
- Add difficulty levels.
- Add more words to the word list.
- Add a scoring system.
- Allow the player to restart the game.

## Conclusion
This project helps beginners understand Python Object-Oriented Programming through a simple and interesting word guessing game. It improves logical thinking, problem-solving skills, and programming knowledge.

**Project Level:** Beginner  
**Project Type:** Python OOP Based Game
