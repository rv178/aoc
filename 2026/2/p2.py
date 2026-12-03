f = [j for j in open("input.txt", "r").read().split("\n") if j][0]
x = "roygbv"
ptr = 0
dist = 0

while f:
    a = [0, 0, 0, 0, 0, 0]
    for i in f:
        t = x.index(i)
        temp = ((t - ptr) % 6) or 6
        a[t] = temp

    dist += max(a)
    ptr = a.index(max(a))
    f = f.replace(x[ptr], '', 1)

print(dist)
