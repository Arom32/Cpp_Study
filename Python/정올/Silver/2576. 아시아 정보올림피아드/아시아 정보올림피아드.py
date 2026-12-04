
n = int(input())

s = []

for _ in range(n):
    s.append(list(map(int,input().split())))

s.sort(key=lambda x: -x[2])

medal = {}
cnt = 0

for c, num, score in s :
    if( medal.get(c, 0) < 2 ):
        print(c, num)
        medal[c] = medal.get(c, 0)+1
        cnt += 1

        if( 3 == cnt ):
            break