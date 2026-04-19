#!/usr/bin/env python3
import sys
from music21 import converter
for line in sys.stdin:
    line = line.strip()
    try:
        s = converter.parse(line)
        detected_key = s.analyze('key')
        print(f"{detected_key.name}\t1")
    except:
        continue
