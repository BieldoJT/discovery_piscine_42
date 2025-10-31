#!/usr/bin/env python3

num1 = input("Enter the first number:\n")
num2 = input("Enter the second number:\n")

mult = int(num1) * int(num2)

print(num1, 'x', num2, '=', mult)

if mult > 0:
	print("This number is positive.")
elif mult < 0:
	print("This number is negative.")
else:
	print("This number is both positive and negative.")
