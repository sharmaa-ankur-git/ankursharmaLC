class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        stack=[]
        res=[]
        def backtrack (open,close):
            if len(stack)==2*n:
                res.append(''.join(stack))
                return 
            if open<n:
                stack.append('(')
                backtrack(open+1,close)
                stack.pop()
            if close<open:
                stack.append(')')
                backtrack(open,close+1)
                stack.pop()
        backtrack(0,0)
        return res
        