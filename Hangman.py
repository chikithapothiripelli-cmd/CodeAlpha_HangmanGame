import random

def hangman_game():
    words = ["python", "data", "science", "hangman", "alpha"]
    word = random.choice(words)
    guessed = set()
    incorrect_guesses = 0
    max_incorrect = 6s

    print("\nWelcome to Hangman Game!")

    while incorrect_guesses < max_incorrect:
        display = " ".join([letter if letter in guessed else "_" for letter in word])
        print(f"\nWord: {display}")
        print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")

        guess = input("Enter a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("Invalid input! Please enter a single letter.")
            continue

        if guess in guessed:
            print("You already guessed this letter!")
            continue

        guessed.add(guess)

        if guess in word:
            print("Good job! Correct guess.")
            if all(letter in guessed for letter in word):
                print(f"\nCongratulations! You guessed the word: {word}")
                break
        else:
            incorrect_guesses += 1
            print("Wrong guess!")

    if incorrect_guesses == max_incorrect:
        print(f"\nGame Over! The word was: {word}")

if __name__ == "__main__":
    hangman_game()
