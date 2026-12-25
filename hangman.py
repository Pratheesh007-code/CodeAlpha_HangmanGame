import random

words = ["apple", "tiger", "python", "school", "banana"]

word = random.choice(words)
guessed_letters = []
attempts = 6

print("================================")
print("       HANGMAN GAME")
print("================================")

while attempts > 0:
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Attempts remaining:", attempts)

    if all(letter in guessed_letters for letter in word):
        print("\nCongratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        attempts -= 1

else:
    print("\nGAME OVER!")
    print("The correct word was:", word)

print("\nThanks for playing!")