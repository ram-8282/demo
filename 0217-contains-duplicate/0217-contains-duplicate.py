class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return bool(len(nums) - len(set(nums)))