import itertools
import re
import math

with open('data/05') as f:
    data = f.read()

instructions = re.findall(r'\[([^\]]*)\]', data)

def press(instruction, value):
    if instruction.isdecimal():
        return int(str(value) + instruction)
    elif "*" in instruction:
        return value * int(instruction[1:])
    elif "/" in instruction:
        return math.floor(value / int(instruction[1:]))
    elif "->" in instruction:
        a, b = instruction.split("->")
        return int(str(value).replace(a,b))
    elif instruction == 'oct':
        return int(str(oct(value))[2:])
    elif instruction == 'bksp':
        if len(str(value)) == 1:
            return 0
        else:
            return int(str(value)[:-1])

options = [p for r in range(1, 4) for p in itertools.product(instructions, repeat=r)]
ends = set()
for option in sorted(options):
    value = 0
    for instruction in option:
        value = press(instruction, value)
    ends.add(value)

print(sum(ends))

