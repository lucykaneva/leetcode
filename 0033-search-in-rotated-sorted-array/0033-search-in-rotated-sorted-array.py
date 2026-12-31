class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        start = 0
        end = len(nums)-1
        while start<=end:
            if nums[end] == target:
                return end
            if nums[start]==target:
                return start
            mid = (start+end)/2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                if nums[mid]>nums[start]:
                    start = mid+1
                else:
                    if target<nums[end]:
                        start = mid+1
                    else:
                        end = mid-1
            else:
                if nums[mid]>nums[end]:
                    if nums[start]>target:
                        start = mid+1
                    else:
                        end = mid-1
                else:
                    end = mid-1
            if nums[end] == target:
                return end
            if nums[start]==target:
                return start
            print("start", start, "end", end)
        return -1
            