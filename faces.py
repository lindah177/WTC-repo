#happy_face = "Hello :)"
#sad_face = "goodbye :("
#faces = input("What?")


def main():
    r = input("what?")
    y = convert(r)
    print(y)


def convert(r):
    greeting = r.replace(":)","🙂").replace(":(","🙁")
    return greeting




main()
#x = input("what?")
#print(x.replace(":(","🙁"))
#
