def solution():
    s = input()
    data = dict()
    for c in s:
        c = c.upper()
        if c in data:
            data[c]+=1
        else:
            data[c]=1
    arr = sorted(data.items(), key=lambda x:x[1])

    if len(arr) == 1:
        print(s[0].upper())
        return

    if arr[-1][1] == arr[-2][1]:
        print('?')
    else:
        print(arr[-1][0])
solution()