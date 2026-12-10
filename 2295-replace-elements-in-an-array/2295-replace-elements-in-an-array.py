
class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:

        # Step 1: Store number and its index
        position = {}

        for i in range(len(nums)):
            position[nums[i]] = i

        # Step 2: Perform all operations
        for old, new in operations:

            # Get the index of old number
            idx = position[old]

            # Replace old with new
            nums[idx] = new

            # Update dictionary
            position[new] = idx

            # Remove old number
            del position[old]

        return nums
