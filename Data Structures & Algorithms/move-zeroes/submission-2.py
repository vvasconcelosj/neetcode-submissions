class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        next_non_zero = 0

        for r in range(len(nums)):
            if nums[r] != 0:
                nums[next_non_zero], nums[r] = nums[r], nums[next_non_zero]
                next_non_zero += 1
        