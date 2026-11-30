class Solution:
    def trailingZeroes(self, n: int) -> int:
        def factorial(n):
            if n==0: return 1
            fact=n*factorial(n-1)
            return fact
        num=factorial(n)
        if num%10==0:
            count=0
            while num%10==0:
                count+=1
                num=num//10
        else:
            return 0
        return count
        