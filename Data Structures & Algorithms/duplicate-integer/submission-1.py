class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sample_dict = {}
        for n in nums:
            if n not in sample_dict:
                sample_dict[n] = 1
            else:
                return True
        return False