class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        # each task is one unit of time
        # minimize idle time

        count = {}
        for x in tasks:
            if x not in count: count[x] = 0
            count[x] += 1
        
        # minheap can be done by heapify not max heap
        # so trick is to convert valeus to negatie that way the highest value is on top only
        #    in negative form so we can convert it to postive easiyl and use the val
        maxheap = [-c for c in count.values()]
        heapq.heapify(maxheap)

        time = 0
        q = deque() #pairs of [-cnt, idleTIme ie n]

        while maxheap or q: #till one of these is not empty
            time += 1
            if maxheap:
                cnt = 1 + heapq.heappop(maxheap)
                if cnt !=0: q.append([cnt, time + n])
                
            if q and q[0][1] == time:
                heapq.heappush(maxheap, q.popleft()[0])
        return time
