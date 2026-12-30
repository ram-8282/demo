class Solution:
    def createTargetArray(self, nums: list[int], index: list[int]) -> list[int]:
        target = []
        for idx, val in zip(index, nums):
            target.insert(idx, val)
        return target

        