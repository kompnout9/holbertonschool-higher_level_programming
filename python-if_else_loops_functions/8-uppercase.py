#!/usr/bin/python3


def uppercase(c):
    for i in c:
        print("{}".format(chr(ord(i) - 32)), end="")
    print()
