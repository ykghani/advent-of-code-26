'''Advent of Code 2026 - Day 5: Rythmic Factory''' 
from aocd.models import Puzzle
from itertools import chain, product
from math import floor
import re

YEAR = 2026
DAY = 5

puzzle = Puzzle(year = YEAR, day= DAY)

inputs = puzzle.input_data.split()

class Microwave:
    
    def __init__(self, inputs):
        self.max_buttons = 3
        self.part_one_total = 0
        self.value = '0'
        self.buttons = {}
        self.unique_values = set()
        
        for inp in inputs:
            
            # Button: [A]
            if re.fullmatch(r"\[\d\]", inp):
                digit = inp[1]
                
                def press_digit(d= digit):
                    if self.value == '0':
                        self.value = d
                    else:
                        self.value += d
                    
                self.buttons[inp] = press_digit
                
            # Button: [*A]
            elif re.fullmatch(r"\[\*\d\]", inp):
                digit = int(inp[2])
                
                def press_mult(d = digit):
                    self.value = str(int(self.value) * d)
                
                self.buttons[inp] = press_mult
            
            # Button: [/A]
            elif re.fullmatch(r"\[/\d\]", inp):
                digit = int(inp[2])
                
                def press_div(d= digit):
                    if d == 0: 
                        raise ZeroDivisionError
                    self.value = str(floor(int(self.value) // d))
                
                self.buttons[inp] = press_div
            
            # Button: [A->B]
            elif re.fullmatch(r"\[\d->\d\]", inp):
                a, b = inp[1:-1].split("->")
                
                def press_replace(old=a, new=b):
                    self.value = self.value.replace(old, new)
                
                self.buttons[inp] = press_replace
            
            # Button: [oct]
            elif re.search(r"\[oct\]", inp):
                
                def press_oct():
                    self.value = f"{int(self.value):o}"
                
                self.buttons[inp] = press_oct
            
            # Button: [bksp]
            elif re.search(r"\[bksp\]", inp):
                
                def press_backspace():
                    if len(self.value) <= 1:
                        self.value = '0'
                    else: self.value = self.value[:-1]
                
                self.buttons[inp] = press_backspace
        
        self.combos = list(product(self.buttons.keys(), repeat= self.max_buttons))
        
    def reset(self):
        self.value = '0'
        
    def press_from(self, start, btn):
        self.value = str(start)
        self.buttons[btn]()
        return int(self.value)
    
    def add_value(self):
        self.unique_values.add(int(self.value))
    
    def part_one(self):
        return sum(self.unique_values)
    
    def part_two_dfs(self):
        visited = self.unique_values.copy()
        stack = list(visited)
        
        while stack:
            node = stack.pop()
            
            for btn in self.buttons.keys():
                next_val = self.press_from(node, btn)
                if next_val > 9999:
                    continue
                if next_val not in visited:
                    visited.add(next_val)
                    stack.append(next_val)
        
        return visited
        
microwave = Microwave(inputs)
for com in microwave.combos:
    for btn in com:
        microwave.buttons[btn]()
    microwave.add_value()
    microwave.reset()

part_one = microwave.part_one()
print(part_one)
puzzle.answer_a = part_one

# Part 2
reachable = microwave.part_two_dfs()
puzzle.answer_b = sum(reachable)