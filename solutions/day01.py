from collections import Counter
from math import prod


with open('data/01') as f:
  data = Counter(f.read().splitlines())

counter = [int(k) for k, _ in data.most_common()]

# part 1
print(prod(counter[:3]))


# part 2
print(prod(counter[:-4:-1]))