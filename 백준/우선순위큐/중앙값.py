import heapq
def solution():
    T = int(input())
    for _ in range(T):
        M = int(input())
        arr = []
        while len(arr) < M:
            arr.extend(map(int, input().split()))
        N = (M//2)+1

        mid = []
        minHeap = []
        maxHeap = []
        heapq.heappush(maxHeap, -arr[0])
        mid.append(arr[0])
        for i in range(1,M-1,2):
            heapq.heappush(minHeap, arr[i])
            heapq.heappush(maxHeap, -arr[i+1])
            if -maxHeap[0] > minHeap[0]:
                heapq.heappush(maxHeap, -heapq.heappop(minHeap))
                heapq.heappush(minHeap, -heapq.heappop(maxHeap))
            mid.append(-maxHeap[0])
        print(N)
        for i in range(0,len(mid),10):
            print(*mid[i:i+10])

solution()







