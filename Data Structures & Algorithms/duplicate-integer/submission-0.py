class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sample_dict = {}
        for n in nums:
            if n in sample_dict:
                return True
            sample_dict[n] = 1
        return False