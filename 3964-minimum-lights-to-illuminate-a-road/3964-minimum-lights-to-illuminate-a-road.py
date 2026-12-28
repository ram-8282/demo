class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        curr = 0
        i = 0
        while i < n:
            curr += diff[i]
            if curr == 0:
                ans += 1
                for k in range(i + 1, min(n, i + 3)):
                    curr += diff[k]
                i += 3
            else:
                i += 1

        return ans