import numpy as np

from advent_of_code import helpers

ex = """
#.###
.##.#
##.##
.#.#.
.##.#
"""
pattern = helpers.read_input_txt_as_list("input.txt")
f = np.array([list(line) for line in pattern])
m, n = f.shape
tree = "#"
tree_count = 0
for i in range(m):
    for j in range(n):
        if f[i][j] == tree:
            max_h = min(m - 1 - i, n - 1 - j)
            for h in range(1, max_h + 1):
                if (
                    (f[i][j + h] == tree)
                    and (f[i + h][j] == tree)
                    and (f[i + h][j + h] == tree)
                ):
                    tree_count += 1

print(tree_count)
