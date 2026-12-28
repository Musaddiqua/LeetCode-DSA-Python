from typing import List

class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        ans = cover = next_free = 0
        for i in range(n):
            cover += diff[i]
            if cover == 0 and i >= next_free:
                ans += 1
                next_free = i + 3

        return ans