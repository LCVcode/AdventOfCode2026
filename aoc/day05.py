import re
from collections import deque
from itertools import product


def run_combo(combo: tuple[str, str, str], state: str='0') -> int:
    for step in combo:
        # Append case
        if re.fullmatch(r"\d+", step):
            state = (state + step).lstrip('0') or '0'
        # Mult case
        elif step[0] == '*':
            state = str(eval(f"{state} * {step[1:]}"))
            continue
        # Div case
        elif step[0] == '/':
            state = str(eval(f"{state} // {step[1:]}"))
        # Replace case
        elif step.find("->") != -1:
            pivot = step.index('-')
            state = state.replace(step[:pivot], step[pivot+2])
        # Octal case
        elif step == "oct":
            state = format(int(state), 'o')
        # Backspace
        elif step == "bksp":
            state = state[:-1] or '0'
        # This should never happen
        else:
            raise ValueError(f"{step} is not a valid step.")

    return int(state)


def part1():
    with open("inputs/day05_1", 'r') as f:
        buttons = [line[1:-1] for line in f.readlines()[0].strip().split(" ")]

    record = set()

    for i in range(1, 4):
        combos = product(buttons, repeat=i)
        for combo in combos:
            number = run_combo(combo, '0')
            record.add(number)

    print(sum(record))


def part2():
    with open("inputs/day05_1", 'r') as f:
        buttons = [line[1:-1] for line in f.readlines()[0].strip().split(" ")]

    record = {'0'}
    queue = deque([('0', button) for button in buttons])

    while len(queue):
        state, button = queue.popleft()

        number = str(run_combo((button, ), state))
        if len(number) > 4 or number in record:
            continue

        record.add(number)
        queue.extend([(number, button) for button in buttons])
    print(sum(map(int, record)))
