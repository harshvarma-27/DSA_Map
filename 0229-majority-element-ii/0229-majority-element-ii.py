from collections import Counter

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        c = Counter(nums)
        ans = []

        for x in c:
            if c[x] > len(nums) // 3:
                ans.append(x)

        return ans