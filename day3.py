with open("day3.txt", "r") as f: data = [[i for i in x.strip()] for x in f.readlines()]

squares = 0
# sample = """#.###
# .##.#
# ##.##
# .#.#.
# .##.#"""
# data = [[i for i in x.strip()] for x in sample.splitlines()]
print(data)
sq = []
coords = [(i, j) for i, l in enumerate(data) for j, el in enumerate(l) if el == "#"]
print(coords)
for c in coords:
        l = []
        for c2 in coords:
            if c2[0] >= c[0]:
                l.append((c2[0] - c[0], c2[1] - c[1])) if c2 != c else None

        for dist in l:
            #print(dist)
            p1 = (c[0], c[1])
            p2 = (c[0] + dist[0], c[1] + dist[1])
            p3 = (c[0] - dist[1], c[1] + dist[0])
            p4 = (p3[0] + dist[0], p3[1] + dist[1])
            if p1 in coords and p2 in coords and p3 in coords and p4 in coords:
                sq.append(tuple(sorted([p1, p2, p3, p4])))

#print(sq)
print(len(set(sq)))