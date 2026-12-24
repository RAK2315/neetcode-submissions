class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        result = []

        def btk(cur:str, openn,close):

            if openn == close == n:
                result.append(cur)
                return
            
            if close > openn: return
            
            if openn < n:
                btk(cur + "(", openn+1, close)
            
            if close < openn:
                btk(cur + ")", openn, close+1)

        btk("", 0 ,0)
        return result