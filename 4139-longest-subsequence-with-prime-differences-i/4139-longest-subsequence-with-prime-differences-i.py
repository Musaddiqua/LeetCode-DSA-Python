class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        primes = [False]*n
        for i in range(2,n):
            primes[i] = True
        for i in range(2,n):
            if primes[i]:
                for j in range(i*2,n,i):
                    primes[j] = False
        dp = [1]*n

        for i in range (n):
            for j in range(i):
                if primes[i-j]:
                    dp[i] = max(dp[i],dp[j]+1)
        return max(dp)