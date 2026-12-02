import copy
out = 0

with open("day2.txt", "r") as f:
    data = f.readlines()[0].strip()

# data = "rybryb"

path = [x for x in "roygbv"]

pos = path.index("r")
consid = {}
finish = []
d2 = [x for x in copy.copy(data)]

while len(d2) > 0:
    consid = {}
    for inst in d2:
        x = path.index(inst)
        y = x - pos if x > pos else (6-pos + x)
        consid[y] = inst

    
    out += max(consid.keys())
    np = consid[max(consid.keys())]
    d2.remove(np)
    pos = path.index(np)
    

print(out)