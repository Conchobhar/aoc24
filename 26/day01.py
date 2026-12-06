import math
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
    return [int(x) for x in (aoc.data_path / f'{name}.txt').open().read().strip().split('\n')]


@aoc.part
def part1(data) -> int:
    cs = defaultdict(lambda: 0)
    ts = [(0,0), (1,0), (2,0)]
    txs = set([0,1,2])
    # ts = {'0':0, '1':0, '2':0}
    # t is items of (x, c) sorted descending

    for x in data:
        cs[x] += 1
        c = cs[x]
        if x in txs:
            for i, (xt, ct) in enumerate(ts):
                if x == xt:
                    ts[i] = (x,c)
                break
        else:
            for i, (xt, ct) in enumerate(ts):
                if c > ct:
                    txs.add(x)
                    ts.insert(i, (x,c))
                    low = ts[-1][0]
                    del ts[-1]
                    txs.remove(low)
                    break

    answer = math.prod([x for x,c in ts])
    return answer


@aoc.part
def part2(data) -> int:
    cs = defaultdict(lambda: 0)
    for di, x in enumerate(data):
        cs[x] += 1
        c = cs[x]
    ts = sorted(cs.items(), key=lambda x:x[1])[0:3]
    answer = math.prod([x for x,c in ts])
    return answer


if __name__ == '__main__': 
    data_test, data = get(day, test=True), get(day)
    part1(data_test, 186276)
    part1(data)
    
    part2(data_test, 193050)
    part2(data)
