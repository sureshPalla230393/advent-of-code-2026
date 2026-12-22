import math
from collections import Counter

from advent_of_code import helpers

input_list = helpers.read_input_txt_as_list("input.txt")
value_counts = Counter(input_list)

least_3 = sorted(value_counts.items(), key=lambda x: x[1])

total = math.prod([int(k) for k, _ in least_3[:3]])

print(total)
