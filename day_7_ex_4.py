import random
stages = ['''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', '''
  +---+
  |   |
      |
      |
      |
      |
=========
''']
word_list = ['ardvark', 'baboon', 'camel']
chosen_word = random.choice(word_list)
a = len(chosen_word)
print(f"the chosen_word is {chosen_word}")

display = []

for x in range(a):
    display += '_'
print(f"{''.join(display)}")
lives = 6
'''
while (display != (list(chosen_word))) or (lives != 0):
    guess = input("guess a letter ")
    for n in range(a):
        letter = chosen_word[n]
        if letter == guess:
            display[n] = letter
            print(f"{' '.join(display)}")
        else:
            lives -= 1
            
     print(stages[n])
    if display == list(chosen_word):
        print("You win")
    elif lives == 0:
        print("You lose")

'''
#or we can do it by the following methode

end_of_the_game = False
while not end_of_the_game:
    guess = input("guess a letter ")
    for n in range(a):
        letter = chosen_word[n]
        if letter == guess:
            display[n] = letter
    print(f"{''.join(display)}")
    if guess not in chosen_word:
        lives -= 1
        if lives == 0:
            end_of_the_game = True
            print('You lose')

    if '_' not in display:
        end_of_the_game = True
        print("you win")   

    print(stages[lives])






