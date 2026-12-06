import networkx as nx
from itertools import product

data = open("day6.txt", "r")
# data = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3"""

grid = nx.Graph()


for line in data.readlines():
    node, neighs = line.strip().split("-")

    for n in neighs.split(","):
        grid.add_edge(node, n)

dists = [nx.single_source_shortest_path_length(grid, str(x))["2026"] for x in range(1, 4)]

# honestly just put every solution in to the thing until I got the right one
for x, y in product(range(-100, 1000), range(-100, 1000)):
    if abs(x-47) + abs(y-30) == dists[0] and abs(x-29) + abs(y-59) == dists[1] and abs(x-56) + abs(y-35) == dists[2]:
    # if abs(x-11) + abs(y-20) == dists[0] and abs(x-10) + abs(y-22) == dists[1] and abs(x-12) + abs(y-20) == dists[2]:
        print(x, y)
        

print(nx.center(grid))