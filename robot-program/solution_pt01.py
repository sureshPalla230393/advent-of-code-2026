from advent_of_code import helpers

program = helpers.read_input_txt_as_list("input.txt")

robo_seq = "roygbv"


########### My naive way #####################
robo_seq_list = [c for c in robo_seq]

# Build step-map
step_map = {}
for i in range(len(robo_seq_list)):
    for j in range(len(robo_seq_list)):
        if j > i:
            step_map[(robo_seq[i], robo_seq[j])] = j - i
        else:
            step_map[(robo_seq[i], robo_seq[j])] = len(robo_seq_list) - i + j


def get_robo_total_dist(program, step_map, start_pos="r") -> int:
    total = 0
    for p in program[0]:
        total += step_map[(start_pos, p)]
        start_pos = p

    return total


print(get_robo_total_dist(program, step_map))


############### Cyclic Modulo patter ############

robo_seq = "roygbv"


def get_robo_dist_modulo(robo_seq, program, start_pos):
    total = 0

    for p in program:
        total += (
            (robo_seq.index(p) - robo_seq.index(start_pos)) % len(robo_seq)
        ) or len(robo_seq)
        start_pos = p

    return total


print(get_robo_dist_modulo(robo_seq, program[0], "r"))
print(get_robo_dist_modulo(robo_seq, robo_seq, "r"))
