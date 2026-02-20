import random

words = ["apple", "tiger", "chair", "bread", "plant"]
secret_word = random.choice(words)

guessed_word = []
for letter in secret_word:
    guessed_word.append("_")

tries = 6

while tries > 0 and "_" in guessed_word:

    print("\nWord:", " ".join(guessed_word))
    guess = input("Guess a letter: ")

    if len(guess) != 1:
        print("Enter only one letter")
        continue

    if guess in secret_word:
        print("Correct!")

        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                guessed_word[i] = guess
    else:
        print("Wrong!")
        tries -= 1
        print("Tries left:", tries)

                # game result
if "_" not in guessed_word:
    print("\nYou won! The word was:", secret_word)
else:
    print("\nYou lost! The word was:", secret_word)
