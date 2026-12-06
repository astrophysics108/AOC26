from functools import cache
data = "[4] [*9] [6] [/2] [1->9] [*7] [0->9] [oct] [bksp]"

@cache
def four(inp):
    if inp == 0:
        return 4
    else:
        return int(str(inp) + "4")

@cache
def mult9(inp):
    return inp * 9

@cache
def six(inp):
    if inp == 0:
            return 6
    else:
            return int(str(inp) + "6")

@cache
def div2(inp):
    return inp // 2

@cache
def onetonine(inp):
    return int("".join(["9" if i == "1" else i for i in str(inp)]))

@cache
def mult7(inp):
    return inp * 7

@cache
def zerotonine(inp):
    return int("".join(["9" if i == "0" else i for i in str(inp)]))

@cache
def octal(inp):
     return int(oct(inp)[2:])

@cache
def bksp(inp):
    if len(str(inp)) == 1:
         return 0
    else:
         return int(str(inp)[:-1])

@cache
def nothing(inp):
     return inp

nums = []
funcs = [four, mult9, six, div2, onetonine, mult7, zerotonine, octal, bksp, nothing]

for x in funcs:
     for y in funcs:
          for z in funcs:
               nums.append(x(y(z(0))))

print(sum(list(set(nums))))
