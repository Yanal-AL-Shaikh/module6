#!/usr/bin/env python3
import sys
import re

lis = sys.argv[1:]

if len(lis) == 2:
    result = re.findall(lis[0], lis[1])

    if len(result) > 0:
        print(len(result))
    else:
        print("none")
else:
    print("none")
