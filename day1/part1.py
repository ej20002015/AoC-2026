with open("input1.txt") as f:
    lines = [line.rstrip() for line in f]

numCount = {}
for line in lines:
    val = int(line)
    newCount = 1
    if val in numCount:
        newCount = numCount[val] + 1
    numCount[val] = newCount

sortedCounts = {k: v for k, v in sorted(numCount.items(), key=lambda item: item[1], reverse=True)}

print(sortedCounts)

l = list(sortedCounts.keys())

sum = l[0] * l[1] * l[2]
print(sum)
