ex = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
from collections import defaultdict, deque

from advent_of_code import helpers

ip = helpers.read_input_txt_as_list("input.txt")
g = defaultdict(set)
q = deque()
for line in ip:
    if line:
        node, nbs = line.split("-")
        for nb in nbs.split(","):
            g[node].add(nb)
            g[nb].add(node)


### Seed the queue ####
dist = {}
for node, nbs in g.items():
    if len(nbs) <= 3:
        q.append(node)
        dist[node] = 0


last_node = None

while q:
    curr = q.popleft()
    nbs = g[curr]
    last_node = curr
    for n in nbs:
        if n not in dist:
            q.append(n)
            dist[n] = dist[curr] + 1

print(last_node)
