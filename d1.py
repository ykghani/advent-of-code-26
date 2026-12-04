'''Advent of Code 2026 - Day 1 Dusty Shed'''

from aocd.models import Puzzle
from collections import Counter
from functools import reduce

YEAR = 2026
DAY = 1

puzzle = Puzzle(year = YEAR, day= DAY)
inp = list(map(int, puzzle.input_data.splitlines()))

counts = Counter(inp)
part_one = reduce(lambda x, y: x * y, [i[0] for i in counts.most_common(3)])
puzzle.answer_a = part_one

# Part 2 - 3 least common items
part_two = reduce(lambda x, y: x * y, [i[0] for i in counts.most_common()[:-4:-1]])
puzzle.answer_b = part_two