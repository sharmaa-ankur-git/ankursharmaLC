class Solution:
    def climbStairs(self, n: int) -> int:
        memo={}
        def no_of_climbs(n):
            if n<=2:
                return n
            if n in memo:
                return memo[n]
            memo[n]=no_of_climbs(n-1)+no_of_climbs(n-2)
            return memo[n]     
        return no_of_climbs(n)   