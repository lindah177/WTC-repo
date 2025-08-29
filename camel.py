case = input("camelcase:")

listed = list(case)
print("snake_case:",end="")

for i in listed:
    upper = i.isupper()
    if upper:
        print("_",i.lower(),sep="",end="")
    else:
        print(i,end="")
print()