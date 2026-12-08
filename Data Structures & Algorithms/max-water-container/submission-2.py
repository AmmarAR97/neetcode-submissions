class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        l, r = 0, len(heights) - 1
        while l <= r:
            x, y = heights[l], heights[r]
            width = r - l
            height = min(x, y)
            max_area = max(max_area, width*height)
            
            if x > y:
                r -= 1
            else:
                l += 1
        return max_area