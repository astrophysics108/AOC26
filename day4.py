from functools import cache
import copy


tot = 0

dt = [x.strip() for x in open("day4.txt", "r").readlines()]
data = ""
for line in dt:
    data += line


def works(target, k):
    inst = [None] * k
    for i, ch in enumerate(target):

        if ch != "?":
            if inst[i % k] == None:
                inst[i % k] = ch
            elif inst[i % k] != ch:
                return False

    return True


for i in range(1, len(data) + 1):
        if works(data, i):
            tot += i
            print(i)
            break

print(tot)