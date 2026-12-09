import math
start = 1622
length = 16
fin = "tqwjdmvk"
# fin = "abcde"
n = 1
# while len(fin) <= start + length:
#     fin += fin[n-1:(2*n)-1][::-1]
#     n += 1

# print(fin[start-1:start+length-1])

out = ""
for i in range(length):
    tot = 1622 + 100000000000000 + i
    while tot > 8:
        n = math.ceil(((-1 + math.sqrt(1 + 8*(tot - 8))) / 2) )
        # print(n)
        k = tot - (((n*(n-1)) // 2) + 8)
        # print(k)
        tot = (2 * n) - k
        # print(tot)
        # input()

  
    out += fin[int(tot) - 1]

print(out)
