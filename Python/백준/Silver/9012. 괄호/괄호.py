import sys
input = sys.stdin.readline
t = int(input())
for _ in range(t):
    s = input().strip()
    stack = []
    ok = True
    for ch in s:
        if ch == '(':
            stack.append(ch)
        else:                  # ')'
            if not stack:      # 짝이 될 '('가 없다
                ok = False
                break
            stack.pop()
    if stack:                  # '('가 남았다
        ok = False
    print('YES' if ok else 'NO')