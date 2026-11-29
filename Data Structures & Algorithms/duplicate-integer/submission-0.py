class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Make set of nums. compare lengths, if not the same. Return False
        nums_set = set(nums)

        if len(nums_set) == len(nums):
            return False

        return True
        