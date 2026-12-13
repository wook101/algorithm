def solution():
    N = int(input())
    board = [[0]*100 for _  in range(100)]
    paper = [list(map(int,input().split())) for _ in range(N)]

    for p in paper:
        x,y = p
        for i in range(10):
            for j in range(10):
                board[i+x][j+y] = 1
    res = 0
    for i in range(100):
        for j in range(100):
            if board[i][j]==1:
                res+=1
    print(res)

solution()