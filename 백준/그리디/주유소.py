def solution():
    n = int(input())
    dist = list(map(int,input().split()))
    city = list(map(int,input().split()))

    cost = 0
    cur = city[0]
    totalDist = 0
    for i in range(1,n):
        target = city[i]
        totalDist += dist[i-1]
        if cur > target:
            cost+=cur*totalDist
            cur = target
            totalDist = 0
    if totalDist > 0:
        cost+=cur*totalDist
    print(cost)

solution()