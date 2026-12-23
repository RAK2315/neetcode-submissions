class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        

        result = []
        cur = []

        def btk(start,total):
            if total == target:
                result.append(cur.copy())
                return
            if total > target: return


            for i in range(start,len(nums)):
                cur.append(nums[i])
                btk(i, total+nums[i])
                cur.pop()
            
        btk(0,0)
        return result