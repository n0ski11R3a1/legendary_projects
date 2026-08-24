#! /usr/bin/python3

import secrets


NUM_CODES = 500
OUTPUT_FILE = "innocent_codes.txt"
DIGIT_COUNT = 6

with open(OUTPUT_FILE, 'a') as f:
    for _ in range(NUM_CODES):
        code = f"{secrets.randbelow(1000000):06d}\n"
        f.write(code)
    
