class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        p = {num : idx for idx, num in enumerate(nums)}
        for i, j in operations:
            idx = p[i]
            nums[idx] = j
            p[j] = idx
            del p[i]
        return nums