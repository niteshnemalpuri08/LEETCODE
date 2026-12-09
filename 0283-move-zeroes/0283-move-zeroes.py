class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        start=0
        n=len(nums)
        for i in range(n):
            if nums[i]!=0:
                nums[start],nums[i]=nums[i],nums[start]
                start=start+1