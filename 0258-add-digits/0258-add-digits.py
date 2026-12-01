class Solution:
    def addDigits(self, num: int) -> int:
        def digit(n):
            if n//10==0:
                return n
            s=n//10
            return (n%10 + digit(s))
        total=digit(num)
        if total//10==0:
            return total
        return self.addDigits(total)
        
        