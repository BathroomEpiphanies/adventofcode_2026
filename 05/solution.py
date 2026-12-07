from typing import Callable
from io import TextIOWrapper

from collections import deque
from functools import partial, reduce
from itertools import product


def parse_input(file_handle:TextIOWrapper) -> list[Callable[[int],int]]:
    def digit(display:int, digit:int) -> int:
        return display*10+digit
    def multiply(display:int, value:int) -> int:
        return display*value
    def divide(display:int, value:int) -> int:
        return display//value
    def replace(display:int, digit1:str, digit2:str) -> int:
        return int(str(display).replace(digit1, digit2))
    def octal(display:int) -> int:
        return int(f'{display:o}')
    def backspace(display:int) -> int:
        return display//10
    buttons:list[Callable[[int],int]] = []
    for button in (b[1:-1] for b in file_handle.readline().strip().split(' ')):
        #print(f']{button}[')
        if button[0]=='*':
            buttons.append(partial(multiply, value=int(button[1:])))
        elif button[0]=='/':
            buttons.append(partial(divide, value=int(button[1:])))
        elif '->' in button:
            a,b = button.split('->')
            buttons.append(partial(replace, digit1=a, digit2=b))
        elif button == 'oct':
            buttons.append(octal)
        elif button == 'bksp':
            buttons.append(backspace)
        else:
            buttons.append(partial(digit, digit=int(button)))
    return buttons


def part1(problem_input:list[Callable[[int],int]]) -> int:
    possibilities:set[int] = set()
    for buttons in product(problem_input, repeat=3):
        possibilities.add(reduce(lambda f,g: g(f), buttons, 0))
    return sum(possibilities)


def part2(problem_input:list[Callable[[int],int]]) -> int:
    possibilities:set[int] = {0}
    queue:deque[int] = deque(possibilities)
    while queue:
        display = queue.popleft()
        for button in problem_input:
            display_ = button(display)
            if display_ not in possibilities and display_<10000:
                possibilities.add(display_)
                queue.append(display_)
    return sum(possibilities)
