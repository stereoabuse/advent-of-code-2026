import re

import networkx as nx

with open('data/06') as f:
  data = f.read()
  
G = nx.Graph()

for line in data.splitlines():
  a, *b = re.findall(r'\d+', line)
  for item in b:
    G.add_edge(a, item)

print(nx.center(G))

