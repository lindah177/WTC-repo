from twttr import shorten

def test_shorten():
    assert shorten("cat") == "ct"
    assert shorten("Twitter") == "Twttr"
    assert shorten("What's your name?") == "Wht's yr nm?"
    assert shorten("CS50") == "CS50"
    assert shorten ("RACE") == "RC"
