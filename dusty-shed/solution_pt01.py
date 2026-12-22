import math
from collections import Counter

from advent_of_code import helpers

input_list = helpers.read_input_txt_as_list("input.txt")

# Using Counter most common method because it uses heap sort.
# Also to find the least common you can either use sorted(items, key=lambda x: x[1], reverse=True) or Counter(input_list).most_common()[:-4:-1]
top_3 = Counter(input_list).most_common(3)

# For continous product we can uses math.prod which is written in C and much more fast than whatever I write!!!
total = math.prod([int(k) for k, _ in top_3])

print(total)
