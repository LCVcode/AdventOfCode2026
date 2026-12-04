

def pairwise_walk(height, width, y_offset=0, x_offset=0):
    for y in range(height):
        for x in range(width):
            yield (y + y_offset, x + x_offset)


def square_coords(y, x, step):
    return ((y + step, x), (y, x + step), (y + step, x + step))


def part1(forest=None):
    return_flag = True if forest else False
    if not forest:
        with open("inputs/day03_1", 'r') as f:
            forest = [line.strip() for line in f.readlines()]

    height = len(forest)
    width = len(forest[0])

    count = 0

    for y, x in pairwise_walk(height - 1, width - 1):
        if forest[y][x] == '.':
            continue

        for step in range(1, min(height - y, width - x)):
            if all(forest[u][v] == '#' for u, v in square_coords(y, x, step)):
                count += 1

    if return_flag:
        return count
    print(count)


def part2():
    with open("inputs/day03_1", 'r') as f:
        forest = [line.strip() for line in f.readlines()]

    height = len(forest)
    width = len(forest[0])

    count = 0

    for y, x, in pairwise_walk(height - 1, width - 1):
        if forest[y][x] == '.':
            continue

        for dy, dx in pairwise_walk(y, width - x - 1, -y, 1):
            _y, _x = y, x

            for _ in range(3):
                _y, _x = _y+dy, _x+dx

                if any((_y < 0, _x < 0, _y >= height, _x >= height)):
                    break

                if forest[_y][_x] == '.':
                    break

                dy, dx = dx, -dy
            else:
                count += 1

    print(count + part1(forest))
