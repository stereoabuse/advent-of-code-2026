with open('data/07') as f:
  data = f.read().splitlines()

table = dict()
for line in data:
  a, *b = line.split()
  table[a] = b

def position(key, offset):
  return complex(*map(int,key[offset].split(',')))

def find_shovel(target):
  entry = table[target]
  if 'at' in entry:
    return position(entry, 2)
  elif 'from' in entry:
    offset = position(entry,1)
    anchor = find_shovel(entry[3])
    return anchor + offset
  elif 'between' in entry:
    p = find_shovel(entry[2])
    q = find_shovel(entry[4])
    return (p + q) / 2

# Part 1
print(find_shovel('SHOVEL'))