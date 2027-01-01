class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

        count = 0
        longest = 0

        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
            else:
                if count > longest:
                    longest = count
                count = 0
        return max(longest, count)
               


        