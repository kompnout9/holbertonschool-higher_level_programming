#!/usr/bin/python3

def uppercase(c):
    for i in c:
        if ord(i) != 32:
            print("{}".format(chr(ord(i) - 32)), end="")
        else:
            print(" ", end="")
    print()
