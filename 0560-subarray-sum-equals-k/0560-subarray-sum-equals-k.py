class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        start = 0
        end = 0
        curr_sum = 0
        ans = 0
        prefix_sum = {0:1}
        for i in range(0, len(nums)):
            curr_sum+=nums[i]
            if curr_sum-k in prefix_sum:
                ans+=prefix_sum[curr_sum-k]
            if curr_sum not in prefix_sum:
                prefix_sum[curr_sum] = 0
            prefix_sum[curr_sum] += 1
        return ans
