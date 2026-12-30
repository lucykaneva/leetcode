class Solution(object):
    def longestConsecutive(self, nums):
        seen = set(nums)
        maxSequence = 0

        for num in seen:
            if num - 1 not in seen:
                length = 1
                while num + length in seen:
                    length += 1
                maxSequence = max(maxSequence, length)
        
        return maxSequence