class Solution:
    def nextGreatestLetter(self, let: list[str], key: str) -> str:
        low=0
        high=len(let)-1
        while(low<=high):
            mid=low+(high-low)//2
            if(let[mid]<=key):
                low=mid+1
            else:
                high=mid-1
        return let[low%len(let)]