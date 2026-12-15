class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        result = []

        def backtrack(start, path, remaining):
            if remaining == 0:
                result.append(path[:])
                return

            for i in range(start, len(nums)):
                if nums[i] > remaining:
                    break                       # prune: sorted, so the rest are bigger too

                path.append(nums[i])      # choose
                backtrack(i, path, remaining - nums[i])  # explore (i, so reuse is allowed)
                path.pop()                      # unchoose

        backtrack(0, [], target)
        return result