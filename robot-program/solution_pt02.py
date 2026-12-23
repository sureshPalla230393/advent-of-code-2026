from advent_of_code import helpers

program = helpers.read_input_txt_as_list("input.txt")[0]

ex = "rybryb"

start_pos = "r"
robo_seq_str = "roygbv"

robo_seq = {ch: idx for idx, ch in enumerate(robo_seq_str)}


def get_modulo_dist(start_pos, next_pos, seq) -> int:
    return (seq[next_pos] - seq[start_pos]) % len(seq) or len(seq)


def get_max_robo_dist(program, robo_seq, start_pos) -> int:
    program = [ch for ch in program]
    re_seq = []
    for _ in range(len(program)):
        max_dist = 0
        for idx in range(len(program)):
            dist = get_modulo_dist(start_pos, program[idx], robo_seq)
            if dist >= max_dist:
                max_dist = dist
                far_point = program[idx]
                far_point_idx = idx

        program.pop(far_point_idx)
        re_seq.append(far_point)
        start_pos = far_point

    total = 0
    start_pos = "r"
    for ch in re_seq:
        total += get_modulo_dist(start_pos, ch, robo_seq)
        start_pos = ch

    return total


print(get_max_robo_dist(program, robo_seq, start_pos))

####################much better solution ################

from collections import Counter


def get_max_robo_dist_v2(program, robo_seq, start_pos) -> int:

    point_counts = Counter(program)
    total = 0
    re_seq = []  ### Just used to print the seq
    for _ in point_counts:
        max_dist = 0
        for k, v in point_counts.items():
            if v > 0:
                dist = get_modulo_dist(start_pos, k, robo_seq)
                if dist >= max_dist:
                    far_point = k
                    max_dist = dist

        total += max_dist + (point_counts[far_point] - 1) * len(robo_seq)
        re_seq.append((far_point, point_counts[far_point]))
        point_counts[far_point] = 0
        start_pos = far_point

    print("".join(ch * cnt for ch, cnt in re_seq))
    return total


print("sol2")
print(get_max_robo_dist_v2(program, robo_seq, start_pos))
