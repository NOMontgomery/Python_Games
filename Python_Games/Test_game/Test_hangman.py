import random
import string



def generate_random_letter():
    list_randon_letter = []
    get_number = int(input("enter how many letter you want here"))
    n = 0
    while n < get_number:
        random_letter = random.choice(string.ascii_letters)
        list_randon_letter.append(random_letter)
        n+=1
    for letter in list_randon_letter:
        print(letter)

# generate_random_letter()


d = {}
d[True] = "T"
d[1] = "one"

print(len(d))
print(d[True])


i = 100

vals = [i for i in range(3)]

result = (i ==100)
print(result)