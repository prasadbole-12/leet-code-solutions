class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        a=0
        b=int(c**0.5)
        while(a<=b):
            if c<2:
                return True
            if a*a+b*b==c:
                return True
            elif a*a+b*b>c:
                b=b-1
            else:
                a=a+1
        return False

        