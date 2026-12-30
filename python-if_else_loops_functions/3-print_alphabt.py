#!/usr/bin/python3
x = chr(97)
for i in range(26):
    if 97 + i != 113 and 97 + i != 101:
        print("{}".format(chr(97+i)), end="")
