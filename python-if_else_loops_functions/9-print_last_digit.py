#!/usr/bin/python3
def print_last_digit(c):
    if c >= 0:
        return c % 10
    else:
        return -1*(10-c % 10)
