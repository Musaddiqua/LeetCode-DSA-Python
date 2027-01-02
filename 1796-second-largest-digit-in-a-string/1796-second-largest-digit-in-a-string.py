class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1

        for num in s:
            if num.isdigit():
                num = int(num)

                if num > first:
                    second = first
                    first = num
                elif num > second and num != first:
                    second = num

        return second