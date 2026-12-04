n, k = map(int, input().split())

a = map(int, input().split())

a = sorted(a, reverse=True)

print(sum(a[:k]) - sum(range(k)))
# print(sum(a[:k]) - k * (k - 1) // 2)
