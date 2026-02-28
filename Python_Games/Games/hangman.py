import random

def easy_words():
    guess_word = ["world"]
    word = random.choice(guess_word).lower()
    return word

def normal_words():
    guess_word = ["differences"]
    word = random.choice(guess_word).lower()
    return word

def hard_words():
    guess_word = ["fractured"]
    word = random.choice(guess_word).lower()
    return word

def hangman():
    print("welcome to hangman")
    n = 1
    while n > 0:
        print(f"Choose difficulty easy, normal, or hard,")
        choose_level = input().lower()
        if choose_level == "easy":
            word = easy_words()
            break
        elif choose_level == "normal":
            word = normal_words()
            break
        elif choose_level == "hard":
            word = hard_words()
            break
        else:
            print("invaild input please enter easy, normal or hard to continue")
            continue
    guessed_letter = set()
    incorrect_guesses = 0
    max_incorrect_guesses = 6
    display_word = ["_"] * len(word)
    print(" ".join(display_word))
    while max_incorrect_guesses > incorrect_guesses and "_" in display_word:
        player_input = input("guess the letter of the word").lower()
        if player_input == "quit":
            break
        if len(player_input) != 1 or not player_input.isalpha():
            print(f"This '{player_input}' is Invaild must be one letter")
            continue
        if player_input in guessed_letter:
            print(f" you already guess this {player_input}")
            continue
        guessed_letter.add(player_input)
        if player_input in word:
            print(f"Correct {player_input} is in the word")
            for index, letter in enumerate(word):
                if letter == player_input:
                    display_word[index] = player_input
        else:
            incorrect_guesses += 1
            print(f"Incorrect {player_input} letter is not in the word you have {max_incorrect_guesses - incorrect_guesses} tries left")

        print(" ".join(display_word))


    if "_" not in display_word:
        print(f"You win {word} was correct")
    elif player_input == "quit":
        print(f"Thank you for playing")

    else:
        print(f"You have not more guess left. {word} was the correct better luck next time")


hangman()

