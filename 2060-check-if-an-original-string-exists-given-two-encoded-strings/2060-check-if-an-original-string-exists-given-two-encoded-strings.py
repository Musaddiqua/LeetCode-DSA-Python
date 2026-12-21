
from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0

            # Process a number in s1
            if i < n and s1[i].isdigit():
                num = 0

                for x in range(i, min(i + 3, n)):
                    if not s1[x].isdigit():
                        break

                    num = num * 10 + int(s1[x])

                    if dfs(x + 1, j, diff + num):
                        return True

            # Process a number in s2
            if j < m and s2[j].isdigit():
                num = 0

                for x in range(j, min(j + 3, m)):
                    if not s2[x].isdigit():
                        break

                    num = num * 10 + int(s2[x])

                    if dfs(i, x + 1, diff - num):
                        return True

            # Match a letter from s1
            if i < n and s1[i].isalpha() and diff < 0:
                if dfs(i + 1, j, diff + 1):
                    return True

            # Match a letter from s2
            if j < m and s2[j].isalpha() and diff > 0:
                if dfs(i, j + 1, diff - 1):
                    return True

            # Both sides have letters and are aligned
            if (i < n and j < m and diff == 0
                    and s1[i].isalpha()
                    and s2[j].isalpha()
                    and s1[i] == s2[j]):
                return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)
