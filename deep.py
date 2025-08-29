answer = input("What is the answer to the Great Question of life, the Universe and Everything?")

"""
if answer == "42":
    print("Yes")
elif answer == "Forty two":
    print("Yes")
elif answer == "forty-two":
    print("Yes")
else:
    print("No")
    """

match answer:
    case "42" | "Forty-Two" | "forty two" | " 42 " | "FoRty TwO" | "forty-two":
        print("Yes")
    case _:
        print("No")
