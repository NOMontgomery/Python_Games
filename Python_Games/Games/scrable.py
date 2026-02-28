import random

def unscrable_words():
    scrable_word = ["rent", "stop", "truck", "different", "fractions","oni", "bang","cooks", "book"]
    random_word = random.choice(scrable_word).lower()
    return random_word




def play_again():
    incorrect_guesses = 3
    while incorrect_guesses > 2:
        player_input_02 = input("Enter yes for next word or no to quit").lower()
        if player_input_02 == "yes" or "no":
            print("Please choose yes to continue or no to quit")
            # continue
        if player_input_02 == "yes":
            print("triggered")
            word = unscrable_words()
            incorrect_guesses = 0



        if player_input_02 == "no":
            print("triggered")
            quit()


def refresh_word(word, get_new_word):
    n = 0
    word = unscrable_words()
    while n < 8:
        print(f"Trying to get new {word}")
        n += 1
        if word not in get_new_word:
            break
        if n == 8:
            print(" you got all the words Good Job!!!")
            quit()

        return word




def play():
    guessed_words = set()
    get_new_word = set()
    used_word = set()
    incorrect_guesses = 0
    max_incorrect_guesses = 6
    word = unscrable_words()

    while max_incorrect_guesses > incorrect_guesses:
        if word in get_new_word and incorrect_guesses == 0:
            n = 0
            while n < 8:
                word = unscrable_words()
                print(f"Trying to get new {word}")
                n += 1
                if word not in get_new_word:
                    break
                if n == 8:
                    print(" you got all the words Good Job!!!")
                    print(get_new_word)
                    quit()
            continue

        scrambled = ''.join(random.sample(word, len(word)))
        print(scrambled)
        player_input = input("What is this word?").lower()
        if player_input == int or not player_input.isalpha():
            print("Incorrect input Try Again")
            continue

        if player_input in guessed_words:
            print(f"you already guess {player_input} Try another word")
            continue
        guessed_words.add(player_input)

        if player_input == word:
            print("Correct")
            get_new_word.add(player_input)
            incorrect_guesses = 0
            play_again()

            continue

        else:
            incorrect_guesses += 1
            print(f"Sorry {player_input} was incorrect you have {max_incorrect_guesses - incorrect_guesses} tries left")
            continue


    if incorrect_guesses == 6:
        print("Sorry that was all your guess")
        while True:
            player_input03 = input("Would you like to try again enter yes or no to quit ").lower()
            if player_input03 == int or not "yes" or "no":
                print("Please enter yes to play or no to quit")
            if player_input03 == "yes":
                play()
            if player_input03 == "no":
                quit()





play()