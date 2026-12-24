class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        result = []
        cur = []

        used = [False]*len(nums)
        # 0 false
        # 1 true

        def btk():
            if len(cur) == len(nums):
                result.append(cur.copy())
                return
            
            for i in range(0, len(nums)):
                if used[i]:
                    continue

                cur.append(nums[i])
                used[i] = True

                btk()

                cur.pop()
                used[i] = False
        btk()
        return result