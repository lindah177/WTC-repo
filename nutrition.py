calories = str(input("Item:")).title()
print("Calories:", end="")

fruits = {
    "Apple": 130,
    "Avocado": 50,
    "Cantaloupe": 110,
    "Grapefruit": 60,
    "Grapes": 90,
    "Honeydew Melon": 50,
    "Kiwifruit": 90,
    "Lemon": 15,
    "Lime": 20,
    "Nectarine": 60,
    "Orange": 80,
    "Peach": 60,
    "Pear": 100,
    "Pineapple": 50,
    "Plums": 70,
    "Strawberries": 50,
    "Sweet Cherries": 100,
    "Tangerine": 50,
    "Watermelon": 80
    }
#lowercase_fruits = [(calories.islower(),calories.isupper())for calories in fruits]
#for calories in lowercase_fruits:
if calories in fruits:
    print(fruits[calories])

print()
