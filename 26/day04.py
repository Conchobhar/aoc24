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


class BarcodeWrapper:

    def __init__(self, s:str):
        self.s = s

    def __repr__(self) -> str:
        return f"BarcodeWrapper({self.s!r})"

    @property
    def nsymbols(self):
        return len(set(self.s) - set('?'))

    @property
    def l(self):
        return len(self.s)

    def draw(self, iw: int):
        """Print s wrapped to rows of width len(s) + iw (iw negative)."""
        w = self.l + iw
        for i in range(0, self.l, w):
            print(self.s[i:i + w])

    def get_min_instructions(self):
        """Wrap the sequence over itself - compare the values of overlapping items
        """
        ninst = self.l
        mid = (self.l//2)
        even = self.l % 2 == 0
        ixrange = list(range(0, mid + (-1 if even else 0))) + list(range(mid-1, -1, -1))
        # try all possible wrapping indicies iw
        # iw represents where the tail of the sequence has wrapped from
        for ittr, iw in enumerate(range(-1, -self.l, -1)):
            for ix in range(0, ixrange[-iw-1]+1):
                # get idxs that define the overlap
                iws = list(range(ix, self.l, self.l + iw))
                vset = set(self.s[i] for i in iws) - set('?')
                if len(vset) < 2:  # either a single non ? symbol or nothing
                    continue
                else:
                    break  #  if one is invalid, stop early
            else:
                ninst = self.l + iw

        return ninst


@aoc.part
def part1(data) -> int:
    return sum(BarcodeWrapper(barcode).get_min_instructions() for barcode in data)


@aoc.part
def part2(data) -> int:
    return BarcodeWrapper(''.join(data)).get_min_instructions()


if __name__ == '__test__':
    bw = BarcodeWrapper('rgbrgbrgbr')
    assert bw.get_min_instructions() == 3
    bw = BarcodeWrapper('o??v???y')
    assert bw.get_min_instructions() == 5
    bw = BarcodeWrapper('??bg?v??')
    assert bw.get_min_instructions() == 4
    bw = BarcodeWrapper('??b?????')
    assert bw.get_min_instructions() == 1


if __name__ == '__main__': 
    data_test, data = get(day, test=True), get(day)
    part1(data_test, 16)
    part1(data)
    
    part2(data)
