class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        while len(stones) > 1:
            stones.sort()
            x,y = stones[-2], stones[-1]
            if x==y:
                stones.pop()
                stones.pop()
            elif x < y:
                y = stones.pop()
                x = stones.pop()
                stones.append(y - x)
        
        if len(stones) == 1: return stones[0]
        else : return 0
        