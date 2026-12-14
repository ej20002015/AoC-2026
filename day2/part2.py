from enum import IntEnum
import collections

class COLOR(IntEnum):
    R = 0
    O = 1
    Y = 2
    G = 3
    B = 4
    V = 5

distance = collections.defaultdict(dict)
distance[COLOR.R][COLOR.R] = 6
distance[COLOR.R][COLOR.V] = 5
distance[COLOR.R][COLOR.B] = 4
distance[COLOR.R][COLOR.G] = 3
distance[COLOR.R][COLOR.Y] = 2
distance[COLOR.R][COLOR.O] = 1

distance[COLOR.O][COLOR.O] = 6
distance[COLOR.O][COLOR.R] = 5
distance[COLOR.O][COLOR.V] = 4
distance[COLOR.O][COLOR.B] = 3
distance[COLOR.O][COLOR.G] = 2
distance[COLOR.O][COLOR.Y] = 1

distance[COLOR.Y][COLOR.Y] = 6
distance[COLOR.Y][COLOR.O] = 5
distance[COLOR.Y][COLOR.R] = 4
distance[COLOR.Y][COLOR.V] = 3
distance[COLOR.Y][COLOR.B] = 2
distance[COLOR.Y][COLOR.G] = 1

distance[COLOR.G][COLOR.G] = 6
distance[COLOR.G][COLOR.Y] = 5
distance[COLOR.G][COLOR.O] = 4
distance[COLOR.G][COLOR.R] = 3
distance[COLOR.G][COLOR.V] = 2
distance[COLOR.G][COLOR.B] = 1

distance[COLOR.B][COLOR.B] = 6
distance[COLOR.B][COLOR.G] = 5
distance[COLOR.B][COLOR.Y] = 4
distance[COLOR.B][COLOR.O] = 3
distance[COLOR.B][COLOR.R] = 2
distance[COLOR.B][COLOR.V] = 1

distance[COLOR.V][COLOR.V] = 6
distance[COLOR.V][COLOR.B] = 5
distance[COLOR.V][COLOR.G] = 4
distance[COLOR.V][COLOR.Y] = 3
distance[COLOR.V][COLOR.O] = 2
distance[COLOR.V][COLOR.R] = 1

counts = {}
with open("part2.txt") as f:
    for c in f.read():
        if not c.isalpha():
            continue
        col = COLOR[c.upper()]
        if col not in counts:
            counts[col] = 1
        else:
            counts[col] += 1

cur = COLOR.R
total = 0
while len(counts) != 0:
    curDict = distance[cur]
    for key in curDict.keys():
        if key in counts:
            counts[key] -= 1
            if counts[key] == 0:
                counts.pop(key)
            dist = curDict[key]
            #print(f"from {cur.name} to {key.name}: {dist}")
            total += dist
            cur = key
            break

print(total)
