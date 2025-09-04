import random

while True:
    try:
        n = int(input("Level:"))
        integer = random.randint(1,n)
        game = int(input("Guess:"))

        if integer > game:
            print("Too small!")
            continue
        elif integer < game:
            print("Too large!")
            continue
        elif game == integer:
            print("Just right!")
            break
    except ValueError:
        continue
