class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        min_num = float("inf")

        if nums[l] < nums[r]:
            return nums[l]
        
        # if r == 1:
        #     if nums[l] < nums[r]:
        #         return nums[l]
        #     return nums[r]

        while l <= r:
            m = (l+r) // 2

            if nums[m] >= nums[l]:
                l += 1
            else:
                r -= 1
            
            min_num = min(min_num, nums[m])
        
        return min_num