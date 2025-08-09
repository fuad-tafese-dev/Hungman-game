import random
word_list = ["ardvark", "baboon", "camel"]
chosen_word = random.choice(word_list)
print(f"The chosen word is {chosen_word}")
guess = input("Guess a letter: ").lower()
display = ''
for x in range(0, len(chosen_word)):
    display += '_'
    list1 = list(display)
    for letter in chosen_word:
        if (letter == guess) and (letter == chosen_word[x]):
            list1[x] = letter
print(list1)