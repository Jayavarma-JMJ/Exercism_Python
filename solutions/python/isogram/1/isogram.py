def is_isogram(phrase):
    temp_set = set()
    for letter in phrase.lower():
        if letter in {" ","-"}:
            continue
        if letter not in temp_set:
            temp_set.add(letter)
        else:
            return False
    return True