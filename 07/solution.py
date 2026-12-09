from io import TextIOWrapper

import re
import z3


def parse_input(file_handle:TextIOWrapper) -> list[str]:
    return [l.strip() for l in file_handle.readlines()]


class Point:
    def __init__(self, name:str) -> None:
        self.name = name
        self.x = z3.Real(f'{name}_x')
        self.y = z3.Real(f'{name}_y')
    def __str__(self):
        return f'{self.x},{self.y}'


class Z3Collection:
    variables:dict[str,Point]
    def __init__(self) -> None:
        self.variables = {}
    def __getitem__(self, name:str) -> Point:
        if name not in self.variables:
            self.variables[name] = Point(name)
        return self.variables[name]
    def items(self):
        return self.variables.items()


class RubbleField:
    
    def __init__(self, problem_input:list[str]) -> None:
        i = 0
        self.expressions = {}
        self.variables = Z3Collection()
        for line in problem_input:
            a = f'{(i:=i+1):010}'
            b = f'{(i:=i+1):010}'
            if match := re.match(r'(\w+) is at ([+-]?\d+),([+-]?\d+)', line): 
                v1,x,y = match.groups()
                self.expressions[a] = self.variables[v1].x==int(x)
                self.expressions[b] = self.variables[v1].y==int(y)
            elif match := re.match(r'(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)', line): 
                v1,dx,dy,v2 = match.groups()
                self.expressions[a] = self.variables[v1].x==self.variables[v2].x+int(dx)
                self.expressions[b] = self.variables[v1].y==self.variables[v2].y+int(dy)
            elif match := re.match(r'(\w+) is between (\w+) and (\w+)', line): 
                v1,v2,v3 = match.groups()
                self.expressions[a] = self.variables[v2].x+self.variables[v3].x==2*self.variables[v1].x
                self.expressions[b] = self.variables[v2].y+self.variables[v3].y==2*self.variables[v1].y
    
    def solve(self):
        solver = z3.Solver()
        for label,expression in self.expressions.items():
            solver.assert_and_track(expression, label)
        solver.check()
        unsat_core = {str(e) for e in solver.unsat_core()}
        solver = z3.Solver()
        for label,expression in self.expressions.items():
            if label not in unsat_core:
                solver.add(expression)
        solver.check()
        self.model = solver.model()
    
    def get_position(self, name) -> str:
        x = self.model[self.variables[name].x]
        y = self.model[self.variables[name].y]
        return ','.join([str(x), str(y)])


def part1(problem_input:list[str]) -> str:
    rubble = RubbleField(problem_input)
    rubble.solve()
    return rubble.get_position('SHOVEL')


def part2(problem_input:list[str]) -> str:
    rubble = RubbleField(problem_input)
    rubble.solve()
    return rubble.get_position('X')
