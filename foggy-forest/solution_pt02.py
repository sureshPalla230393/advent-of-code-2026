import numpy as np

from advent_of_code import helpers

ex = """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""

tree = "#"
tree_count = 0
diag_tree_count = 0
ip = helpers.read_input_txt_as_list("input.txt")
mat = np.array([list(line) for line in ip if line])

print(mat)
print(mat.shape)

for i in range(mat.shape[0]):
    for j in range(mat.shape[1]):
        if mat[i][j] == tree:
            max_step = min(mat.shape[0] - 1 - i, mat.shape[1] - 1 - j)

            for h in range(1, max_step + 1):
                if (
                    mat[i][j + h] == tree
                    and mat[i + h][j] == tree
                    and mat[i + h][j + h] == tree
                ):
                    tree_count += 1


for i in range(mat.shape[0]):
    for j in range(mat.shape[1]):
        if mat[i][j] == tree:
            max_step = min(mat.shape[0] - 1 - i, mat.shape[1] - 1 - j)
            c_step = j + 1
            for r in range(i + 1, mat.shape[0]):
                for c in range(c_step, mat.shape[1]):
                    if mat[r][c] == tree:
                        row_step = r - i
                        col_step = c - j
                        if (
                            (i + col_step) < mat.shape[0]
                            and (j - row_step) >= 0
                            and (r + col_step) < mat.shape[0]
                            and (c - row_step) >= 0
                        ):
                            if (
                                mat[i + col_step][j - row_step] == tree
                                and mat[r + col_step][c - row_step] == tree
                            ):
                                diag_tree_count += 1


print(tree_count + diag_tree_count)
