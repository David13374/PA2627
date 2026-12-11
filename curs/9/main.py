intervals = []
with open("file.txt") as f:
    n = int(f.readline())
    for (idx, line) in enumerate(f):
        ls = line.strip().strip("[)").split(",")
        intervals.append((int(ls[0]), int(ls[1]), idx + 1))

intervals.sort(key = lambda x: x[1])
print(f"{intervals[0][2]}: [{intervals[0][0]}, {intervals[0][1]})")
us = 0
for i in range(1, n):
    current_int = intervals[i]
    if intervals[us][1] <= current_int[0]:
        print(f"{current_int[2]}: [{current_int[0]}, {current_int[1]})")
        us = i
