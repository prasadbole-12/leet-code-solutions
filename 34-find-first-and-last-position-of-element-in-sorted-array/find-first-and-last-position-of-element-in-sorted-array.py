class Solution:
    def searchRange(self, arr: list[int], t: int) -> list[int]:
        ans = -1
        low, high = 0, len(arr) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if arr[mid] == t:
                ans = mid
                high = mid - 1
            elif arr[mid] < t:
                low = mid + 1
            else:
                high = mid - 1
        if ans == -1:
            return [-1, -1]
        ans1 = -1
        low, high = 0, len(arr) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if arr[mid] == t:
                ans1 = mid
                low = mid + 1
            elif arr[mid] < t:
                low = mid + 1
            else:
                high = mid - 1
        return [ans, ans1]
