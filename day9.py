import copy

data = open("day9.txt", "r").readlines()
data = [[x for x in line.strip()] for line in data]

rel = {"|":("down","up"), "-":("left","right"), "F":("down","right"), "7":("down","left"), "L":("up","right"), "J":("up","left"), "#":()}
relinv = {frozenset(v):k for k,v in rel.items()}
opp = {"down":"up","up":"down","left":"right","right":"left"}
directions = {"up":(-1,0),"down":(1,0),"left":(0,-1),"right":(0,1)}
base_print = {"|":2,"-":3,"F":5,"7":7,"L":11,"J":13,"#":0,".":0}

def find_print_time(data):
    out = 0
    for i,line in enumerate(data):
        for j,el in enumerate(line):
            out += base_print[el]*(1+j*1000+i)
    return out

def fix_grid(grid2):
    grid = copy.deepcopy(grid2)
    rows = len(grid)
    cols = len(grid[0])
    possible = {}

    for row,line in enumerate(grid):
        for col,el in enumerate(line):
            if el == ".":
                possible[row,col] = set(rel.keys())-{"#"}
            elif el == "#":
                possible[row,col] = {frozenset()}
            else:
                possible[row,col] = {el}

    cont = True
    while cont:
        cont = False
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "#":
                    continue
                old = possible[row,col]
                new = set(old)
                for shape in old:
                    connections = rel[shape]
                    for direction,(dr,dc) in directions.items():
                        nr,nc = row+dr,col+dc
                        connected = direction in connections
                        if not (0 <= nr < rows and 0 <= nc < cols):
                            if connected:
                                new.discard(shape)
                                break
                            continue
                        if grid[nr][nc] == "#":
                            if connected:
                                new.discard(shape)
                                break
                            continue
                        compatible = False
                        for other in possible[nr,nc]:
                            other_connections = rel[other]
                            if (opp[direction] in other_connections) == connected:
                                compatible = True
                                break
                        if not compatible:
                            new.discard(shape)
                            break
                if new != old:
                    possible[row,col] = new
                    cont = True

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == "." and len(possible[row,col]) == 1:
                grid[row][col] = next(iter(possible[row,col]))

    return grid

new = [""]
old = copy.deepcopy(data)
cont = True

while cont:
    new = fix_grid(old)
    if new == old:
        cont = False
    old = copy.deepcopy(new)

[print("".join(line)) for line in new]
print(find_print_time(new))