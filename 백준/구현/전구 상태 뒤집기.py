def solution():
    n = int(input())
    first_arr = list(map(int,input().split()))
    light = list(map(int,input().split()))

    arr = []
    for i in range(len(first_arr)):
        if light[i]==1:
            arr.append(-first_arr[i])
        else:
            arr.append(first_arr[i])

    # 최댓값과 현재 부분합
    max_sum = current_sum = arr[0]

    for i in range(1,n):
        # 이전 합을 이어가는 것보다 현재 원소부터 새로 시작하는 게 큰 경우
        if arr[i] > current_sum + arr[i]:
            current_sum = arr[i]
        else:
            current_sum += arr[i]

        if current_sum > max_sum:
            max_sum = current_sum

    base_sum = 0
    for i in range(n):
        if light[i] == 1:
            base_sum += first_arr[i]

    print(base_sum + max_sum)

solution()