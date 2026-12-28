class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        # heapq - heapq.heapify(nums)
        # by efault makes min heaps not max heaps poosible so a trick is
        # to negate all values so that way the highest value become on top 
        # like [10,20,30], if negative values, 30 comes on top

        max_heap = [-x for x in nums]
        heapq.heapify(max_heap)

        for i in range(k):
            x = heapq.heappop(max_heap)
        return -x