def main():
    meal_time = convert(input("What time is it?"))

    if 7.00 <= meal_time <= 8.00:
        print("Breakfast time")
    elif 12.00 <= meal_time <= 13.00:
        print("Lunch time")
    elif 18.00 <= meal_time <= 19.00:
        print("Dinner time")
    else:
        print("")

def convert(time):
    hours, minutes, = time.split(":")
    time = float(hours) + float(minutes) / 60
    return time

if __name__ == "__main__":
    main()