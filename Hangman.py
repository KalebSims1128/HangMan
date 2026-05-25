# Hangman in Python

# from wordslist import words    # import words from another file if using one
import random                    # import random module

words = ("apple", "orange", "banana", "coconut", "pineapple")
# tuple of possible words


# dictionary where key = wrong guesses and value = hangman drawing
hangman_art = {
    0: ("   ",                  # no body parts
        "   ",
        "   "),

    1: (" o ",                  # head
        "   ",
        "   "),

    2: (" o ",                  # head + body
        " | ",
        "   "),

    3: (" o ",                  # head + body + left arm
        "/| ",
        "   "),

    4: (" o ",                  # head + body + both arms
        "/|\\",
        "   "),

    5: (" o ",                  # head + body + arms + left leg
        "/|\\",
        "/  "),

    6: (" o ",                  # full body
        "/|\\",
        "/ \\")
}


def display_man(wrong_guesses):        # function to display hangman
    print("***********")
    for line in hangman_art[wrong_guesses]:  # loop through art lines
        print(line)
    print("************")


def display_hint(hint):                # display hidden word
    print(" ".join(hint))              # join letters with spaces


def display_answer(answer):            # display full answer
    print(" ".join(answer))


def main():
    answer = random.choice(words)      # randomly select a word
    hint = ["_"] * len(answer)         # create list of blanks
    wrong_guesses = 0                  # count wrong guesses
    guessed_letters = set()            # store guessed letters
    is_running = True                  # controls game loop

    while is_running:
        display_man(wrong_guesses)     # show hangman
        display_hint(hint)             # show current word progress

        guess = input("Enter a letter: ").lower()
        # get user input and convert to lowercase

        if len(guess) != 1 or not guess.isalpha():
            # check if input is one valid letter
            print("Invalid input")
            continue

        if guess in guessed_letters:   # check if already guessed
            print(f"{guess} is already guessed")
            continue                   # prevents counting same guess again

        guessed_letters.add(guess)     # add guess to set

        if guess in answer:            # if guess exists in answer
            for i in range(len(answer)):   # loop through word
                if answer[i] == guess:     # check letter match
                    hint[i] = guess        # reveal letter

        else:
            wrong_guesses += 1         # increase wrong guesses

        if "_" not in hint:            # if no blanks remain
            display_man(wrong_guesses)
            display_answer(answer)
            print("YOU WIN!")
            is_running = False

        elif wrong_guesses >= len(hangman_art) - 1:
            # if max wrong guesses reached
            display_man(wrong_guesses)
            display_answer(answer)
            print("YOU LOSE!")
            is_running = False


if __name__ == "__main__":             # run only if file executed directly
    main()
