from collections import defaultdict, deque

from advent_of_code import helpers

G = defaultdict(set)

ip = helpers.read_input_txt_as_list("input.txt")

for line in ip:
    if line:
        node, nbs = line.split("-")
        for nb in nbs.split(","):
            G[node].add(nb)
            G[nb].add(node)


print(len(G["1"]))
print(len(G["2"]))
print(len(G["3"]))
print(len(G["2026"]))

coords = {}
coords["1"] = (47, 30)
coords["2"] = (29, 59)
coords["3"] = (56, 35)

###seed the queue####

q = deque()

q.append("1")
