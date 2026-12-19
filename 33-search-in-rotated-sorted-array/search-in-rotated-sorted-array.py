class Solution:
    def search(self, arr: list[int], t: int) -> int:
        low=0
        high=len(arr)-1
        while(low<=high):
            mid=low+(high-low)//2
            if t==arr[mid]:
                return mid
                break
            elif arr[low]<=arr[mid]:
                if arr[low]<=t<arr[mid]:
                    high=mid-1
                else:
                    low=mid+1

            else:
                if arr[mid]<t<=arr[high]:
                    low=mid+1
                else:
                    high=mid-1
        return -1      



        
        