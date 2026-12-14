from collections import deque
def solution():
    N = int(input())
    arr = list(map(int, input().split()))
    d = deque((i, arr[i]) for i in range(N))
    res = []
    move = 0
    while d:
        if move > 0:
            for _ in range(abs(move)-1):
                d.append(d.popleft())
        elif move < 0:
            for _ in range(abs(move)):
                d.appendleft(d.pop())
        idx, element = d.popleft()
        res.append(idx + 1)
        move = element
    print(' '.join(map(str,res)))

solution()
