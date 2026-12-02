import importlib
import sys



def main(args):
    day = int(args[0])
    module = importlib.import_module(f"aoc.day{day:02d}")

    part = int(args[1])
    
    if part == 1:
        module.part1()
    else:
        module.part2()


if __name__ == "__main__":
    main(sys.argv[1:])
