import random

# 1 se 100 ke beech random number
secret_number = random.randint(1, 100)

print("Number Guessing Game!")
print("1 se 100 ke beech number guess karo.")

while True:
    guess = int(input("Apna guess batao: "))

    if guess < secret_number:
        print("Thoda bada number try karo!")
    elif guess > secret_number:
        print("Thoda chhota number try karo!")
    else:
        print("Sahi pakde! 🎉")
        break
