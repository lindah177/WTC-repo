x = str(input("Input:"))

#listed = list(x)
print("Output:", end="")

for i in x:
        print(i.strip('aeiouAEIOU'),sep="",end="")

print()