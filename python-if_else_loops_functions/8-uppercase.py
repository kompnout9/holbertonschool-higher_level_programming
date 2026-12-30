#!/usr/bin/python3

def uppercase(c):
    word = []
    for i in c:
        x = i
        if ord(x) == 32:
            x = " "
        elif ord(x) == 0:
            x = ""
        elif ord(x) >= 97 and ord(x) <= 122:
            x = chr(ord(x)-32)
        else:
            x = x
        word.append(x)
    word = "".join(word)
    print("{}".format(word))
