ORDER = "roygbv"


def step_distance(start: str, finish: str) -> int:
    if start == finish:
        return len(ORDER)

    return (ORDER.index(finish) - ORDER.index(start) + len(ORDER)) % len(ORDER)


def part1():
    with open("inputs/day02_1", 'r') as f:
        route = 'r' + f.read().strip()

    steps = 0
    for i in range(len(route) - 1):
        s, f = route[i:i+2]
        steps += step_distance(s, f)

    print(steps)


def part2():
    with open("inputs/day02_1", 'r') as f:
        route = f.read().strip()

    new_order = ORDER[0] + ORDER[::-1][:-1]
    new_route = 'r' + ''.join(c*route.count(c) for c in new_order)

    steps = 0
    for i in range(len(new_route) - 1):
        s, f = new_route[i:i+2]
        steps += step_distance(s, f)

    print(steps)
