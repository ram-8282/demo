class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        for i in range(len(nums)):
            lsum=sum(nums[0:i])
            rsum=sum(nums[i+1:len(nums)])

            if lsum==rsum:
                return i
        return -1
        