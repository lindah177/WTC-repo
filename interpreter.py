math = input("Expression:")
x, y, z = math.split(" ")

x = float(x)
z = float(z)

if y == "+":
    r = x + z
elif y == "-":
    r = x - z
elif y == "*":
    r = x * z
elif y == "/":
    r = x / z


print(f"{r:.1f}")
