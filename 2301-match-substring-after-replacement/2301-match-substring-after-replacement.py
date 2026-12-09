
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        # Step 1: Store mappings in a set
        allowed = set()

        for old, new in mappings:
            allowed.add((old, new))

        n = len(s)
        m = len(sub)

        # Step 2: Check every possible starting position
        for i in range(n - m + 1):

            match = True

            # Step 3: Compare characters
            for j in range(m):

                if s[i + j] != sub[j] and (sub[j], s[i + j]) not in allowed:
                    match = False
                    break

            # Step 4: If all characters match
            if match:
                return True

        return False
