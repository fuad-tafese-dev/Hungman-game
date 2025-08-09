import random
word_list = ["ardvark", "baboon", "camel"]
chosen_word = random.choice(word_list)
print(f"The chosen word is {chosen_word}")
guess = input("Guess a letter: ").lower()
display = ''
for letter in chosen_word:
    display += '_'
list1 = list(display)
for letter in chosen_word:
    if letter == guess:
        if chosen_word == 'ardvark':
            if letter == 'a':
                list1[0] = 'a'
                list1[4] = 'a'
            elif letter == 'r':
                list1[1] = 'r'
                list1[5] = 'r'
            elif letter == 'd':
                list1[2] = 'd'
            elif letter == 'v':
                list1[3] = 'v'
            elif letter == 'k':
                list1[6] = 'k'
        if chosen_word == 'baboon':
            if letter == 'b':
                list1[0] = 'b'
                list1[2] = 'b'
            elif letter == 'a':
                list1[1] = 'a'
            elif letter == 'o':
                list1[3] = 'o'
                list1[4] = 'o'
            elif letter == 'n':
                list1[5] = 'n'
        if chosen_word == 'camel':
            if letter == 'c':
                list1[0] = 'c'
            elif letter == 'a':
                list1[1] = 'a'
            elif letter == 'm':
                list1[2] = 'm'
            elif letter == 'e':
                list1[3] = 'e'
            elif letter == 'l':
                list1[4] = 'l'
       # display = ''.join(list1)
print(list1)
