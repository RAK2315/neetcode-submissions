class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        """
        distances = []
        for p in points:
            x, y = p[0], p[1]
            d = x*x + y*y
            distances.append([d, [x,y]])
        distances.sort()
        res = []
        for i in range(k):
            ele = distances[i]
            res.append(ele[1])
        return res
        """



        #alternative
        distances = [(x*x + y*y, x,y) for x, y in points]
        heapq.heapify(distances)
        result = []
        for i in range(k):
            dist, x, y = heapq.heappop(distances)
            result.append([x,y])
        return result


