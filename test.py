import heapq as heap

q = []
heap.heappush(q, 3)
heap.heappush(q, 1)
heap.heappush(q, 4)
heap.heappush(q, 1)
heap.heappush(q, 5)
print(heap.heappop(q))

print(q)