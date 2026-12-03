class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        n=len(nums)
        def heapify(n,i):
            while True:
                largest=i
                left=2*i+1
                right=2*i+2

                if left<n and nums[left]>nums[largest]:
                    largest=left
                if right<n and nums[right]>nums[largest]:
                    largest=right
                if largest==i:
                    break
                nums[i],nums[largest]=nums[largest],nums[i]
                i=largest
        for i in range(n//2-1,-1,-1):
            heapify(n,i)
        for i in range(n-1,0,-1):
            nums[i],nums[0]=nums[0],nums[i]
            heapify(i,0)
        return nums
        