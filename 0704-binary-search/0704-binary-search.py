class Solution:
    def search(self, nums: list[int], target: int) -> int:
        def binsearch(low,high):
            if low>high:
                return -1
            mid=low+(high-low)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]<target:
                return binsearch(mid+1,high)
            else:
                return binsearch(low,mid-1)
        return binsearch(0,len(nums)-1)
        