counts = {}
data = []
with open("day1data.txt", "r") as f:
    for line in f:
        line = int(line.strip())
        data.append(line)

for num in data:
    if num not in counts.keys():
        counts[num] = data.count(num)

mins = []

for i in range(3):
    val = min(counts.values())
    for x in counts.keys():
        if counts[x] == val:
            mins.append(x)
            counts[x] = 1000

print(mins[0] * mins[1] * mins[2])