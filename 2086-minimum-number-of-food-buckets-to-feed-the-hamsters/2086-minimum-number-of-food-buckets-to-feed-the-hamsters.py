
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:

        n = len(hamsters)
        buckets = 0
        i = 0

        while i < n:

            if hamsters[i] == 'H':

                # Check if already fed by left bucket
                if i > 0 and hamsters[i - 1] == 'B':
                    i += 1
                    continue

                # Place bucket on right if possible
                if i + 1 < n and hamsters[i + 1] == '.':
                    hamsters = hamsters[:i + 1] + 'B' + hamsters[i + 2:]
                    buckets += 1

                # Otherwise place bucket on left
                elif i > 0 and hamsters[i - 1] == '.':
                    hamsters = hamsters[:i - 1] + 'B' + hamsters[i:]
                    buckets += 1

                # Cannot feed this hamster
                else:
                    return -1

            i += 1

        return buckets
