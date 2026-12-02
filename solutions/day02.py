with open('data/02') as f:
  data = f.read().strip()

pattern = 'roygbv'
program = 'r' + data

distance = {}
for i1, start in enumerate(pattern):
  for i2, end in enumerate(pattern):
    if (i2 - i1) % len(pattern) == 0:
      distance[f'{start}{end}'] = 6
    else:
      distance[f'{start}{end}'] = (i2 - i1) % len(pattern)

# part 1
print(sum(distance[program[i:i+2]] for i in range(len(program) -1) ))

# part 2
order = 'rvbgyo'

pointer = 'r'
total = 0
for letter in sorted(data, key=lambda c: order.index(c)):
  total += distance[pointer+letter]
  pointer = letter
print(total)
