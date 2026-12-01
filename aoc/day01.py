from collections import Counter
from functools import reduce
from operator import mul


def part1():
    with open("inputs/day01_1", 'r') as f:
        box_ids = tuple(map(lambda x: int(x.strip()), f.readlines()))

    counter = Counter(box_ids)
    high_counts = counter.most_common()[:3]
    print(reduce(mul, [count[0] for count in high_counts], 1))


def part2():
    with open("inputs/day01_1", 'r') as f:
        box_ids = tuple(map(lambda x: int(x.strip()), f.readlines()))

    counter = Counter(box_ids)
    low_counts = counter.most_common()[::-1][:3]
    print(reduce(mul, [count[0] for count in low_counts], 1))
