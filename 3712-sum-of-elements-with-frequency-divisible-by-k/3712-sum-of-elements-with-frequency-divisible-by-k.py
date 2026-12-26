class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        s=set(nums)
        s1=0
        for i in s:
            c=nums.count(i)
            if c % k == 0:
                s1 = s1 + c*i
        return s1


        