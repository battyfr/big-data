#!/usr/bin/env python3
import sys
current_key = None
current_count = 0
for line in sys.stdin:
    try:
        key, count = line.strip().split('\t', 1)
        if current_key == key:
            current_count += int(count)
        else:
            if current_key: print(f"{current_key}\t{current_count}")
            current_key = key
            current_count = int(count)
    except: continue
if current_key: print(f"{current_key}\t{current_count}")
