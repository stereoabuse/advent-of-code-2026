with open('data/03') as f:
  data = f.read().splitlines()


forest = {complex(i,j): c for j, r in enumerate(data)
                        for i, c in enumerate(r.strip())}
trees = set(k for k,v in forest.items() if v == '#')

MAX_LENGTH = int(max(tree.real for tree in trees))


part_1 = 0
part_2 = 0
for tree in trees:
  for length in range(1, MAX_LENGTH + 1):
        for j_length in range(MAX_LENGTH + 1):
            d = complex(length, j_length)
            if all([tree + d in trees, tree + d * 1j in trees, tree + d + d * 1j in trees]):
                if j_length == 0:
                   part_1 += 1
                part_2 += 1
print(part_1)
print(part_2)

