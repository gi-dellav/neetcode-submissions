class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(0, len(nums)):
            for j in range(0, len(nums)):
                if i == j:
                    continue
                vi = nums[i]
                vj = nums[j]
                if (vi + vj) == target:
                    return [i, j]
        return []
        