class Solution:
    def canSplitArray(self, nums: List[int], m: int) -> bool:
        n = len(nums)
        # If array has 2 or fewer elements, always possible
        if n <= 2:
            return True
        
        # We need at least one pair of adjacent elements with sum >= m
        # Because we can always work around that pair
        for i in range(n - 1):
            if nums[i] + nums[i + 1] >= m:
                return True
        
        return False