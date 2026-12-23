problem = """
Given an array of daily energy readings readings, find the maximum increase from an earlier day to a later day (readings[j] - readings[i] where j > i). If the readings never increase, return 0
"""

readings = [7, 1, 5, 3, 6, 4]
max_diff = 0
min_seen = readings[0]

for i in range(1, len(readings)):
    diff = readings[i] - min_seen
    max_diff = max(diff, max_diff)
    min_seen = min(readings[i], min_seen)

print(max_diff)


problem = """
You have a list of sensor calibration values vals. You can pick any two values (in any order). Return the largest possible difference between them.
You also have to return the indices (i, j) of the two values that produce the max difference (without sorting)
"""

vals = [12, -4, 7, 25, 3]

max_diff = 0
min_seen = vals[0]
max_seen = vals[0]
min_idx = 0
max_idx = 0

for idx, v in enumerate(vals):
    if v < min_seen:
        min_seen = v
        min_idx = idx
    if v > max_seen:
        max_seen = v
        max_idx = idx
print(max_idx, min_idx)
print(max_seen - min_seen)


problem = """
Given an array of distinct integers nums, return all pairs [a, b] (with a < b) that achieve the minimum absolute difference across the entire array, sorted in ascending order.
"""

nums = [4, 3, 2, 1]

import math
from itertools import combinations

combs = combinations(nums, 2)  ###O(n^2)

s = sorted(combs, key=lambda item: math.fabs(item[0] - item[1]))  ### O(nlogn)

min_diff = math.fabs(s[0][1] - s[0][0])

final_list = []
for a, b in s:
    if math.fabs(a - b) == min_diff:
        final_list.append((a, b))
    else:
        break

print(min_diff)
print(final_list)

########## updated ##############

s = sorted(nums)
min_diff = float("inf")
for i in range(len(s) - 1):
    diff = s[i + 1] - s[i]

    if diff < min_diff:
        final_list = [(s[i], s[i + 1])]
        min_diff = diff

    elif diff == min_diff:
        final_list.append((s[i], s[i + 1]))
print(final_list)


problem = """
You have an array of integers nums of even length. Pair them up into n / 2 disjoint pairs (a, b) so that the sum of |a - b| across all pairs is as large as possible. Return that maximum sum.
"""

nums = [1, 4, 2, 8, 3, 7]

s = sorted(nums)


total = 0
for i in range(len(s) // 2):
    total += s[len(s) - 1 - i] - s[i]

print(total)
