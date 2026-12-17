def solution():
    s = input()
    arr = s.split('-')
    res = 0
    for i in range(len(arr)):
        val = sum([int(num) for num in arr[i].split('+')])
        if i==0:
            res+=val
        else:
            res-=val
    return res

print(solution())
