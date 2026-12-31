class Solution:
    def findGCD(self, nums: list[int]) -> int:
        mi = min(nums)
        mx = max(nums)

        if mx % mi == 0:
            return mi

        for i in range(mi // 2, 0, -1):
            if mi % i == 0 and mx % i == 0:
                return i

        