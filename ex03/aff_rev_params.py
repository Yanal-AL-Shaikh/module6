#!/usr/bin/env python3
import sys
lis=sys.argv[1:]
if len(lis) >= 2: 
    for i in lis[::-1]:
        print(i)
else:
    print("None")