#!/usr/bin/env python3

array = [2, 8, 9, 48, 8, 22, -12, 2]
new_array = []
print(array)
for i in array:
	if i > 5:
		new_array.append(i+2)
my_set = set(new_array)
print(my_set)
