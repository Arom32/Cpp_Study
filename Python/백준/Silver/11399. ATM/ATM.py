n = int(input())
p = map(int,input().split())
p_sorted = sorted(p)

total = 0
wait = 0

for t in p_sorted:
    wait += t
    total += wait

print(total)


