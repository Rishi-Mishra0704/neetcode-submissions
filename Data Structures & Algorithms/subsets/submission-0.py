class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        def bt(start, paths):
            result.append(paths[:])
            for i in range(start, len(nums)):
                paths.append(nums[i])
                bt(i+1, paths)
                paths.pop()
            
        bt(0,[])
        return result