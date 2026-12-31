class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

        longest = 0
        count = 0

        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
            else:
                if count > longest:
                    longest = count
                count = 0
        return max(count, longest)
        