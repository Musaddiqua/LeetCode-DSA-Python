
class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:

        n = len(nums)

        total_sum = sum(nums)
        left_sum = 0

        min_diff = float('inf')
        answer = 0

        for i in range(n):

            # Update left sum
            left_sum += nums[i]

            # Calculate left average
            left_avg = left_sum // (i + 1)

            # Calculate right sum
            right_sum = total_sum - left_sum

            # Calculate right average
            if i == n - 1:
                right_avg = 0
            else:
                right_avg = right_sum // (n - i - 1)

            # Calculate absolute difference
            diff = abs(left_avg - right_avg)

            # Update minimum difference
            if diff < min_diff:
                min_diff = diff
                answer = i

        return answer
