import random
word_list = ["ardvark", "baboon", "camel"]
chosen_word = random.choice(word_list)
print(f"The chosen word is {chosen_word}")

display = ''
a = len(chosen_word)
for x in range(0, a):
    display += '_'

list1 = list(display)

for letter in chosen_word:
    while a != x:
        guess = input("Guess a letter: ").lower()
        if (letter == guess) and (letter == chosen_word[x]):
            list1[x] = letter
            print(list1)
print(list1)