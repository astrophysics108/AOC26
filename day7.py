import sys
data = [x.strip() for x in open("day7.txt", "r")]
visiting = []
sys.setrecursionlimit(10000)

# data = """A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# SHOVEL is at 10185,13797
# D is between E and B""".splitlines()

def find_coord(point):
    global visiting

    if point in visiting:
        raise ValueError(f"Circular dependency involving {point}")

    visiting.append(point)

    try:
        for line in data:
            if line.startswith(point + " "):
                    if "is at" in line:
                        coords = [int(x) for x in line.split("is at")[1].split(",")]
                        return coords

                    if "is between" in line:
                        points = [x for x in line.split(" is between ")[1].split(" and ")]
                        c1, c2 = find_coord(points[0]), find_coord(points[1])
                        return [(c1[0] + c2[0]) / 2, (c1[1] + c2[1]) / 2]

                    if "from" in line:
                        dists = [int(x) for x in line.split(" from ")[0].split(" is ")[1].split(",")]
                        p_ref = find_coord(line.split(" from ")[1])
                        return [p_ref[0] + dists[0], p_ref[1] + dists[1]]

        # for part 2 with weird implicit definitions
        for line in data:
            try:
                if "is between" in line:
                    points = [x for x in line.split(" is between ")[1].split(" and ")]
                    if point == points[0]:
                        c2 = find_coord(line.split(" is between ")[0])
                        c1 = find_coord(points[1])
                        return [c2[0] + (c2[0] - c1[0]), c2[1] + (c2[1] - c1[1])]

                    elif point == points[1]:
                        c2 = find_coord(line.split(" is between ")[0])
                        c1 = find_coord(points[0])
                        return [c2[0] + (c2[0] - c1[0]), c2[1] + (c2[1] - c1[1])]

                elif "from" in line:
                    if line.split(" from ")[1] == point:
                        dists = [int(x) for x in line.split(" from ")[0].split(" is ")[1].split(",")]
                        p_ref = find_coord(line.split()[0])
                        return [p_ref[0] - dists[0], p_ref[1] - dists[1]]

            except (ValueError, RecursionError):
                continue

        raise ValueError(f"Could not resolve {point}")

    finally:
        visiting.pop()

print(find_coord("X")) # change to "SHOVEL" for p1