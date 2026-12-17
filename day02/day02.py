from collections import Counter

TRACK = "roygbv"
FNAME = "day02-in.txt"
with open(FNAME, 'r') as f:
    PROGRAM = f.readlines()[0].rstrip()
PROGRAM = "rybryb"
# print(PROGRAM)

# *** part 1 ***
def get_distance(track: str, now: chr, target: chr) -> int:
    track_len = len(track)
    cur_pos, new_pos = track.index(now), track.index(target)
    if new_pos <= cur_pos:
        new_pos += track_len
    return new_pos - cur_pos

def count_steps(track: str, program: str) -> int:
    steps = 0
    cur_pos, new_pos = 0, 0
    track_len = len(track)
    for cmd in program:
        new_pos = track.index(cmd)
        # if the next position requires the robot to go 'backwards',
        # it should complete 1 whole iteration of the track before landing
        if new_pos <= cur_pos:
            new_pos += track_len
        # then count the difference
        cur_steps = new_pos - cur_pos
        steps += cur_steps
        # set our current position to a point within the original track,
        cur_pos = new_pos % track_len
    return steps
# print("PART 1 | steps =", count_steps(TRACK, PROGRAM))


# *** part 2 *** - to be rethought