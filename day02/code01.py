import re

start_re = "^"
greedy_pattern = ".*?"
pattern = "obbvb"
with open('./input_example1.txt', 'r') as file:
    pattern = file.read()
# greedy_pattern_join = re.compile(start_re + "".join([greedy_pattern+i for i in pattern]))
ans = 0
que = "roygbv"

from itertools import cycle

a = cycle("oygbvr")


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
# print(ans)