'''Advent of Code 2026 - Day 3: Foggy Forest''' 
from aocd.models import Puzzle
from collections import Counter

YEAR = 2026
DAY = 3

puzzle = Puzzle(year = YEAR, day= DAY)

grid = [list(i) for i in puzzle.input_data.splitlines()]
r_max, c_max = len(grid), len(grid[0])

squares = set()

def define_coords(y, x, dy, dx) -> list:
    p = complex(y, x)
    v = complex(dy, dx)
    corners = [p, p + v, p + v + v * 1j, p + v * 1j]
    return [(int(p.real), int(p.imag)) for p in corners]

def in_bounds(coords: list) -> bool: 
    return all(0 <= c[0] < r_max and 0 <= c[1] < c_max for c in coords)

def all_trees(coords: list) -> bool:
    return all(grid[c[0]][c[1]] == '#' for c in coords)

seen = Counter()
part_two = True

dy_lim = r_max if part_two else 1 

for y in range(r_max):
    for x in range(c_max):
        if grid[y][x] == '#':
            for dy in range(dy_lim):
                for dx in range(1, c_max):
                    coords = define_coords(y, x, dy, dx)
                    if in_bounds(coords) and all_trees(coords):
                        seen[frozenset(coords)] += 1

if part_two:
    puzzle.answer_b = len(seen)
else: 
    puzzle.answer_a = len(seen)