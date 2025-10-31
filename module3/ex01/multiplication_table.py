#!/usr/bin/env python3

num = input("Enter a number\n")
if not num.lstrip('-').lstrip('+').isdigit():
	print("Error")
	exit(1)
else:
	mult = 0
	while mult < 10:
		print(mult, 'x', num,'=', mult*int(num))
		mult += 1
