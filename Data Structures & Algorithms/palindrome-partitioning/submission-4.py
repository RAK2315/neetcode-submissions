class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        result = []
        cur = []

        def btk(start):

            if "".join(cur) == s: 
                result.append(cur.copy())
                return
            
            for end in range(start, len(s)):
                sub = s[start:end+1]
                if sub == sub[::-1]:
                    cur.append(sub)
                    btk(end+1)
                    cur.pop() 
        
        btk(0)
        return result