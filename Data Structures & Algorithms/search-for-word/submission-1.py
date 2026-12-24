class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        rows = len(board)
        cols = len(board[0])

        # given word
        def dfs(r, c, i):
            if i == len(word): return True

            #out of o bounds
            if r<0 or r>= rows or c<0 or c>=cols: 
                return False

            # not matching letter
            if board[r][c] != word[i]:
                return False

            temp = board[r][c]
            board[r][c] = "#"

            found = ( dfs(r-1, c, i+1) or
                    dfs(r+1, c, i+1) or
                    dfs(r, c+1, i+1) or
                    dfs(r, c-1, i+1)
            )

            board[r][c] = temp # undo temporary change

            return found
            

        for i in range(rows):
            for c in range(cols):
                x = dfs(i, c ,0)
                if x: return True
        
        return False