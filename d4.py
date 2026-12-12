'''Advent of Code 2026 - Day 4: Perlious Pier''' 
from aocd.models import Puzzle
from collections import Counter

YEAR = 2026
DAY = 4

puzzle = Puzzle(year = YEAR, day= DAY)

inp = puzzle.input_data.splitlines()
# print(inp)

def min_repeating_instruction(inp: str) -> tuple: 
    n = len(inp)
    for k in range(1, len(inp) // 2 + 1):
        sub = inp[: k]
        padded = inp
        if n % k != 0:
            # inp += sub * (n % k)
            padded += sub[n % k: ]
        
        if '?' in sub: 
            pass
        
        if sub * (len(inp) // k) == padded:
            return (sub, k)
    
    return (inp, len(inp))

tests = [
    ("rgbrgbrgbr", 3),    # passes today
    ("rgbrgbrgbrg", 3),   # fails: inp mutated across iterations
    ("rgrg", 2),          # fails: k == n // 2 never tested
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("r?g", 3),
    ("rgrb", 4),
    ("???", 1),
    ("r", 1),
]
# sum of the first six == 16

for test in tests:
    print(f"Calculated: {min_repeating_instruction(test[0])}    Expected: {test[1]}")