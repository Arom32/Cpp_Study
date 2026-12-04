import sys
input = sys.stdin.readline

n, m = map(int, input().split())

rows = []
cols = []

for _ in range(m) :# 점 정보
    r,c = map(int, input().split())
    rows.append(r)
    cols.append(c)

rows.sort()
cols.sort()

mr = rows[m//2] # 행 중앙값
mc = cols[m//2] # 열 중앙값

total = 0

for r in rows:
    total += abs(r - mr)
for c in cols: 
    total += abs(c - mc)

print(total)