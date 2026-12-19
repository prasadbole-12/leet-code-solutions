class Solution:
    def mySqrt(self, x: int) -> int:
        low=1
        high=x//2
        ans=0
        if (x<2):
            return x 
        while(low<=high):
            mid=low+(high-low)//2
            if mid*mid>x:
                high=mid-1
            else:
                ans=mid
                low=mid+1
        return ans

        