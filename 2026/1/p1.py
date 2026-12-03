import math
f = [j for j in open("input.txt", "r").read().split("\n") if j]
d = {n: f.count(n) - 1 for n in dict.fromkeys(f)}
print(math.prod([int(x[0]) for x in sorted(d.items(), key = lambda i: i[1])][-3:]))
