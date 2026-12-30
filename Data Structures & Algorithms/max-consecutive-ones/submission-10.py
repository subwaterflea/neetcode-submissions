class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

        longest = 0
        count = 0

        for num in nums:
            if num == 1:
                count += 1
            else:
                if count > longest:
                    longest = count
                count = 0

        return max(longest, count)
        