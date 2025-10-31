#!/usr/bin/env python3

str = input()

for i in str:
	if i.isupper():
		print(i.lower(),end='')
	else:
		print(i.upper(),end='')
print()
