#!/usr/bin/python3
def print_last_digit(c):
    if c >= 0:
        print(c % 10, end="")
    else:
        print(10-c % 10, end="")
