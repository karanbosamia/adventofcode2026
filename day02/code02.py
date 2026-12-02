import re

start_re = "^"
greedy_pattern = ".*?"
pattern = "groovyyoyo"
with open('./input_example1.txt', 'r') as file:
    pattern = file.read()
# greedy_pattern_join = re.compile(start_re + "".join([greedy_pattern+i for i in pattern]))
ans = 0
que = "roygbv"

from itertools import cycle

a = cycle("oygbvr")
c_dict = {
    "r": 6,
    "v": 5,
    "b": 4,
    "g": 3,
    "y": 2,
    "o": 1
}
rev_map = {
    v: k
    for k, v in c_dict.items()
}

for k, v in c_dict.items():
    pattern = pattern.replace(k, str(v))

print(pattern)

new_pattern = sorted([int(l) for l in pattern], reverse=True)

print(new_pattern)
new_pattern = "".join(rev_map[x] for x in new_pattern)
print(new_pattern)
pattern=new_pattern
# k = greedy_pattern_join.match(que)

# if k.group(0):
#     ans = len(k.group(0))-1
count = 0
for i in pattern:
    print("PATTERN>>>>>>", i)
    for j in a:
        print("J>>>>>>", j)
        count+=1
        if i == j:
            print("BREAKING")
            break

print(count)
# # print(ans)