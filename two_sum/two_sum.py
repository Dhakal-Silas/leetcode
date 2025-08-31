class Solution:
    def two_sum(self, nums, target):
        seen = {}
        for index, num in enumerate(nums):
            cp_num = target - num
            if cp_num in seen:
                return [seen[cp_num], i]
            seen[num] = i
        return None
