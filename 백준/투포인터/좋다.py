def solution():
    N = int(input())
    arr = list(map(int,input().split()))
    if N == 1 or N == 2:
        return 0
    arr.sort()
    cnt = 0
    for k in range(N):
        left, right=0, N-1
        while left < right:
            if left==k:
                left+=1
                continue
            if right==k:
                right-=1
                continue
            if arr[k] > arr[left]+arr[right]:
                left+=1
            elif arr[k] < arr[left]+arr[right]:
                right-=1
            else:
                cnt+=1
                break
    return cnt
print(solution())
