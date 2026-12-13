def solution():
    arr = [list(map(int, input().split())) for _ in range(9)]
    maxVal = 0
    x, y = 0, 0
    for i in range(9):
        for j in range(9):
            if arr[i][j] >= maxVal:
                maxVal = arr[i][j]
                x, y = i, j
    print(maxVal)
    print(x+1, y+1)

solution()