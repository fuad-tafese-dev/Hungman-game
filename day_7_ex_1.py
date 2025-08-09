import random
word_list = ["ardvark", "baboon", "camel"]
chosen_word1 = (word_list[0])
chosen_word2 = random.choice(word_list[1])
chosen_word3 = random.choice(word_list[2])
guess = input("Guess a letter: ").lower()
if (guess == 'a') and (chosen_word1 == 'a') and (chosen_word2 == 'a') and (chosen_word3 == 'a'):
    print("word_list[0] = True___True__ word_list[1] = _True____ word_list[2] _True___")
elif (guess == 'r') and (chosen_word1 == 'r'):
    print("word_list[0] = _True___True_ word_list[1] = ______ word_list[2] _____")
elif (guess == 'd') and (chosen_word1 == 'd'):
    print("word_list[0] = __True____ word_list[1] = ______ word_list[2] _____")
elif (guess == 'v') and (chosen_word1 == 'v'):
    print("word_list[0] = ___true___ word_list[1] = ______ word_list[2] _____")
elif (guess == 'k') and (chosen_word1 == 'k'):
    print("word_list[0] = ______True word_list[1] = ______ word_list[2] _____")
elif (guess == 'b') and (chosen_word2 == 'b'):
    print("word_list[0] = _______ word_list[1] = True_True___ word_list[2] _____")
elif (guess == 'o') and (chosen_word2 == 'o'):
    print("word_list[0] = _______ word_list[1] = ___TrueTrue_ word_list[2] _____")
elif (guess == 'n') and (chosen_word2 == 'n'):
    print("word_list[0] = _______ word_list[1] = _____True word_list[2] _____")
elif (guess == 'c') and (chosen_word3 == 'c'):
    print("word_list[0] = _______ word_list[1] = ______ word_list[2] True____")
elif (guess == 'm') and (chosen_word3 == 'm'):
    print("word_list[0] = _______ word_list[1] = ______ word_list[2] __True__")
elif (guess == 'e') and (chosen_word3 == 'e'):
    print("word_list[0] = _______ word_list[1] = ______ word_list[2] ___True_")
elif (guess == 'l') and (chosen_word3 == 'l'):
    print("word_list[0] = _______ word_list[1] = ______ word_list[2] ____True")
else:
    print("You Guessed an not in the chosen letter")


    #or guess == 'r' or guess == 'd' or guess == 'v'
    #or guess == 'k' or guess == 'b' or guess == 'o' or guess == 'n'
    #or guess == 'c' or guess == 'e' or guess == 'm' or guess == 'l') and (chosen_word1 == )

