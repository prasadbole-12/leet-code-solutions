class Solution:
    def findMin(self, arr: list[int]) -> int:
        low=0
        high=len(arr)-1
        while(low<high):
            mid=low+(high-low)//2
            if(arr[mid]<arr[high]):
                high=mid
            elif(arr[mid]>arr[high]):
                low=mid+1
            else:
                high=high-1
        return arr[low]