class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        x=nums.copy()
        x.sort()
        if x[-1]>=2*x[-2]:
            return nums.index(x[-1])
        return -1