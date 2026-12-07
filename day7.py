data = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""".splitlines()

for line in data:
    if line.startswith("SHOVEL"):
        points = line.split(" is between ")[1].split(" and ")
        print(points)
        break

def find_coord(point):
    for line in data:
        if line.startswith(point + " "):
            if "is at" in line:
                coords = [int(x) for x in line.split("is at")[1].split(",")]
                return coords
            elif "is between" in line:
                pass
            

