import copy
data = """...#..
......
F...F.
L..7..
......
...#..""".splitlines()
data = [[x for x in line] for line in data]

rel = {"|":("down", "up"), "-":("left", "right"), "F":("up", "right"), "7":("up","left"), "L":("down", "left"), "J":("right", "down"), "#":()}
relinv = {("down", "up"):"|", ("left", "right"):"-", ("left","up"):"F", ("right","up"):"7", ("down", "left"):"L", ("down","right"):"J", ():"#"}
opp = {"down":"up", "up":"down", "left":"right", "right":"left"}

def find_print_time(data):
    base_print = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13, "#": 0, ".": 0}
    out = 0
    for i, line in enumerate(data):
        for j, el in enumerate(line):
            out += base_print[el] * (1 + j*1000 + i)

    return out

def fix_grid(grid2):
    grid = [[copy.copy(x) for x in lin] for lin in (copy.copy(grid2))]
    for row, line in enumerate(grid):
        for col, el in enumerate(line):
            if el == ".":
                surr = [(row + x, col + y) for x in range(-1, 2) for y in range(-1, 2) if 
                        (0 <= row+x < len(data) and 0 <= col+y < len(line))
                          and (x == 0 or y == 0) and not (x== 0 and y == 0) and grid[row + x][col + y] != "#"]
                dir = []
                if [grid[x][y] == "." for x, y in surr].count(False) >= 2:
                    for y, x in surr:
                        if grid[y][x] != ".":
                            if y == row:
                                if x == col + 1:
                                    rel_pos = "left"
                                else:
                                    rel_pos = "right"
                            else:
                                if y == row + 1:
                                    rel_pos = "down"
                                else:
                                    rel_pos = "up"

                            # print(rel_pos, grid[y][x], rel[grid[y][x]])
                            if rel_pos in rel[grid[y][x]]:
                                dir.append(rel_pos)

                if len(surr) == 2:
                    for y, x in surr:
                        if y == row:
                            if x == col - 1:
                                rel_pos = "left"
                            else:
                                rel_pos = "right"
                        else:
                            if y == row + 1:
                                rel_pos = "down"
                            else:
                                rel_pos = "up"
                    
                        dir.append(rel_pos)

                if tuple(sorted(dir)) in relinv.keys() and dir != []:
                        grid[row][col] = relinv[tuple(sorted([opp[sorted(dir)[0]], opp[sorted(dir)[1]]]))]
                        
    return grid


new = [""]
old = copy.copy([x for x in data])
cont = True
while cont:
    
    new = fix_grid(old)
    if new == old:
        cont = False
    old = copy.copy(new)

[print("".join(line)) for line in new]
print(find_print_time(new))