f = [j for j in open("input.txt", "r").read().split("\n") if j][0]
d = { 'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5 }
ptr = 0
dist = 0

for i in f:
    dist += ((d[i] - ptr) % 6) or 6
    ptr = d[i]

print(dist)

# def pp(ptr: int):
#     print(ptr)
#     print("roygbv")
#     print(' ' * ptr, '^', sep='')

# pp(ptr)

