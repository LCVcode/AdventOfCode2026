def part1():
    with open("inputs/day04_1", 'r') as f:
        barcodes = [line.strip() for line in f.readlines()]

    total = 0

    for code in barcodes:
        for stride in range(1, len(code)):
            for offset in range(stride):
                if len(set(code[offset::stride]) - {'?'}) > 1:
                    break
            else:
                total += stride
                break
        else:
            total += len(code)

    print(total)


def part2():
    with open("inputs/day04_1", 'r') as f:
        barcode = ''.join([line.strip() for line in f.readlines()])

    for stride in range(1, len(barcode)):
        for offset in range(stride):
            if len(set(barcode[offset::stride]) - {'?'}) > 1:
                break
        else:
            print(stride)
            break
    else:
        print(stride)

