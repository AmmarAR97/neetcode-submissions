class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums = nums1 + nums2
        nums.sort()

        is_even = len(nums) % 2 == 0
        if not is_even:
            return float(nums[len(nums) // 2])
        
        if len(nums) == 2:
            return float((nums[0] + nums[1]) / 2)

        round_up = math.ceil(len(nums) / 2)
        floor = math.floor(len(nums) / 2)
        if round_up == floor:
            floor -= 1

        return float((nums[round_up] + nums[floor]) / 2)