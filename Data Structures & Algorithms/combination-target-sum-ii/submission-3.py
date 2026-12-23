class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        
        result = []
        cur = []
        nums.sort()
        def btk(start,total):

            if total == target:
                result.append(cur.copy())
                return
            if total > target:return

            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i-1]:
                    continue
                
                cur.append(nums[i])
                btk(i+1, total+nums[i])
                cur.pop()
            
        btk(0,0)
        return result