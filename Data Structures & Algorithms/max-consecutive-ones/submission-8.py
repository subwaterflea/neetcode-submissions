class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

        i = 0
        checkpoint = 0
        count = 0

        while i < len(nums):
            if nums[i] == 1:
                count += 1

            if count > checkpoint:
                checkpoint = count

            if nums[i] != 1:
                count = 0

            i += 1

        return checkpoint
        