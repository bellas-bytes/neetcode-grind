class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        curr_nums = {}

        for num in nums:
            if num in curr_nums.keys():
                return True
            else:
                curr_nums[num] = 1
        return False