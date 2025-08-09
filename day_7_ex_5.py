import random
import Hungman_art
import Hungman_word
print(Hungman_art.logo)
word_list = Hungman_word.word_list
chosen_word = random.choice(word_list)
#print(f'Pssst, the solution is {chosen_word}.')
length_of_chosen_word = len(chosen_word)
lives = 6
end_of_the_game = False
blanks = []
for i in range(length_of_chosen_word):
    blanks += '_'
print(f"{''.join(blanks)}")
while not end_of_the_game:
    guess = input("Guess a letter: ")
    if guess in blanks:
        print(f"You've already guessed {guess}")
    for position in range(length_of_chosen_word):
        letter = chosen_word[position]
        if letter == guess:
            blanks[position] = letter

    if guess not in chosen_word:
        print(f"You guessed a letter {guess} that's not in the word.You lose alife")
        lives -= 1
        if lives == 0:
            end_of_the_game = True
            print("You lose !!")

    print(f"{''.join(blanks)}")

    if '_' not in blanks:
        end_of_the_game = True
        print("You win !!!")

    print(Hungman_art.stages[lives])




