class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        result=[]
        cols=set()       
        diag1=set()      
        diag2=set()     
        queens=[-1]*n  
        def backtrack(row: int) -> None:
            if row==n:
                board=[]
                for col in queens:
                    s=['.'] * n
                    s[col]='Q'
                    board.append(''.join(s))
                result.append(board)
                return
            for col in range(n):
                if col in cols or (row - col) in diag1 or (row + col) in diag2:
                    continue
                queens[row]=col
                cols.add(col)
                diag1.add(row-col)
                diag2.add(row+col)
                backtrack(row+1)
                cols.remove(col)
                diag1.remove(row - col)
                diag2.remove(row + col)
        backtrack(0)
        return result
        