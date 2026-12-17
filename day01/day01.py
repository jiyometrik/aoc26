# day 01: dusty shed
from collections import Counter
fname = "day01-in.txt"
with open(fname, "r") as f:
    contents = f.readlines()
nums = [int(line.rstrip()) for line in contents]

# establish a Counter object to keep track of frequencies autonatically
cnt = Counter(nums)
print(cnt)

ans = 1
for it, _ in cnt.most_common(3):
    ans *= it
print(ans)

# do the same for the 3 least common ids
sol = 1
keys = list(cnt.keys())[-3:]
for k in keys:
    sol*=k
print(sol) # WARN the list `keys` seems to ignore the keys with frequency 1, why?
