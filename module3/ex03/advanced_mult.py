#!/usr/bin/env python3

num = int(0)


while num < 11:
	num2 = 0
	print("Table of",num, end='')
	print(":",end=" ")
	while num2 < 11:
		print_num = num2 * num
		print(print_num, end=" ")
		num2+=1
	num+=1
	print()
