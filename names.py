SUFFIXES = ("ltd", "limited")


def company_key(name):
    words = name.casefold().split()
    if len(words) > 1 and words[-1] in SUFFIXES:
        words.pop()
    return " ".join(words)


def display_name(name):
    return company_key(name).title()
