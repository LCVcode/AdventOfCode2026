import aoc
import importlib
import sys



def main():
    print("Hello from 2026!")


if __name__ == "__main__":
    args = sys.argv[1:]
    day = int(sys.argv[1])
    module = importlib.import_module(f"aoc.day{day:02d}")

    part = int(args[1])
    
    if part == 1:
        module.part1()
    else:
        module.part2()

    main()
    print(dir(aoc.day01))

