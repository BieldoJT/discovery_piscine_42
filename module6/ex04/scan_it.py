#!/usr/bin/env python3


import sys
import re

if len(sys.argv) > 2:
	if len(re.findall(sys.argv[1], sys.argv[2])) != 2:
		print('none')
	else:
		print(2)
else:
	print('none')
