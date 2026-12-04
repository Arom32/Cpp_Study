n = int(input())

color = {}

for _ in range(n):
    x,y = map(int, input().split())

    if y not in color:
        color[y] = []

    color[y].append(x)

total = 0 

for c in color:
    pos = sorted(color[c])
    for i in range(len(pos)):
        if i == 0:                      # 맨 왼쪽
            total += pos[1] - pos[0]

        elif i == len(pos) - 1:         # 맨 오른쪽
            total += pos[i] - pos[i-1]

        else:                           # 가운데
            total += min(pos[i] - pos[i-1], pos[i+1] - pos[i])

print(total)