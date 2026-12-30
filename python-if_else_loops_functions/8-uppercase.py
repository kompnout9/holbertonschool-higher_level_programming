#!/usr/bin/python3


def uppercase(c):
    word = []
    for i in c:
        x = i
        if ord(x) == 32:
            x = " "
        elif ord(x) >= 97 and ord(x) <= 122:
            x = chr(ord(x)-32)
        elif ord(x) >= 65 and ord(x) <= 90:
            x = x
        elif ord(x) >= 48 and ord(x) <= 57:
            x = x
        else:
            x = ""
        word.append(x)
    word = "".join(word)
    print("{}".format(word))
