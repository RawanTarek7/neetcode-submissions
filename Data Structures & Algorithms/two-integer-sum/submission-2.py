class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prev_map = {}
        for i, num in enumerate(nums):
            needed = target - num
            if needed in prev_map:
                return [prev_map[needed],i]
            prev_map[num] = i
        return [] 