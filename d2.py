'''Advent of Code 2026 - Day 2: Fulminating Farmland'''

from aocd.models import Puzzle

YEAR = 2026
DAY = 2

puzzle = Puzzle(year = YEAR, day= DAY)

inp = puzzle.input_data
print(inp)

pos = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

idx, dist = 0, 0

for c in inp:
    dist += (pos[c] - idx - 1) % 6 + 1
    idx = pos[c]

puzzle.answer_a = dist 

# Part 2
part_two, idx = 0, 0
order = {
    'r': 0,
    'v': 1,
    'b': 2,
    'g': 3,
    'y': 4,
    'o': 5} # Greedy order of sorting waypoints to maximize distance 
sorted_inp = sorted(inp, key= lambda c: pos[c])

for c in sorted_inp:
    wp = order[c]
    part_two += (wp - idx - 1) % 6 + 1
    idx = wp

print(part_two)
puzzle.answer_b = part_two