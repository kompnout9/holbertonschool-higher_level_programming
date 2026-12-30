#!/usr/bin/python3
def print_last_digit(c):
    if c >= 0:
        return print(c % 10, end="")
    else:
        return print(10-c % 10, end="")
