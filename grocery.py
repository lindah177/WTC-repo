grocery_list = {}
while True:
    try:
        item = str(input()).upper().strip()
        #grocery_list.append(item)
        if item not in grocery_list:
            grocery_list[item] = 1
        else:
             grocery_list[item] += 1

    except EOFError:
        alphabet = dict(sorted(list(grocery_list.items())))
        for item in alphabet:
            print(alphabet[item],item, sep=" ")
        break
    except KeyError:
        pass