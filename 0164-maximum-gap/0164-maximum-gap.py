class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        nums.sort()
        maxum=0
        if len(nums)<2:
            return 0
        for i in range (len(nums)-1):
            maxum=max(nums[i+1]-nums[i],maxum)
        return maxum