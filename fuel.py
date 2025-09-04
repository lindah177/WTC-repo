while True:
    try:
        fuel = input("Fraction:")
        a, b = fuel.split("/")
        a = int(a)
        b = int(b)
        percentage = (a / b)*100
        if percentage <= 1:
            print("E")
            break
        elif a > b:
             pass
        elif percentage >= 99:
             print("F")
             break
        else:
            print(round(percentage),"%",sep="")
            break
    except (ValueError, ZeroDivisionError):
        pass



