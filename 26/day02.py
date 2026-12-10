import bisect
from pathlib import Path
from typing import Any, List, Dict, Set, Tuple
from collections import defaultdict
from itertools import product, permutations, combinations
# product gets every pairing
#   permutations excludes (self, self)
#   combinations excludes ordering
from tqdm import tqdm

import aoc


day = Path(__file__).stem


def get(day:int, test=False):
    name = f'{day}' + ('_test' if test else '')
    return (aoc.data_path / f'{name}.txt').open().read().strip().split('\n')


c2v = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

class Robot:

    def __init__(self, prog:str):
        self.prog = prog

    def walk(self):
        p = 'r'
        dt = 0
        for s in self.prog:
            sv = c2v[s]
            pv = c2v[p]
            
        dist = ...
        return dist

assert Robot('roygbv').walk() == 11
assert Robot('vbgyor').walk() == 30
assert Robot('vvvvvv').walk() == 35


@aoc.part
def part1(data) -> int:

    answer = ...
    return answer


@aoc.part
def part2(data) -> int:

    answer = ...
    return answer


if __name__ == '__main__': 
    data_test, data = get(day, test=True), get(day)
    part1(data_test, ...)
    part1(data)
    
    part2(data_test, ...)
    part2(data)
