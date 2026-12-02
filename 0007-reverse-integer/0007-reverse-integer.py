class Solution:
    def reverse(self, x: int) -> int:
        int_max=2147483647
        sign=-1 if x<0 else 1
        x=abs(x)
        rev=0
        while x!=0:
            digit=x%10
            x//=10
            if rev> int_max//10 or (rev==int_max//10 and digit>7):
                return 0
            rev=rev*10 + digit
        return sign*rev