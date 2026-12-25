class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        collec = {
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        } 

        result = []
        

        def btk(start, cur):
            if len(cur) == len(digits):
                result.append(cur)
                return
            
            for c in collec[digits[start]]:
                btk(start+1, cur + c)

        if digits:
            btk(0, "")
        
        return result