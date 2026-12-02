class Solution:
    def maxArea(self, heights: List[int]) -> int:
        largest = 0
        left, right = 0, len(heights) - 1

        while left < right: 
            height = min(heights[left], heights[right])

            width = right - left 

            current = width * height 

            largest = max(largest, current)

            if heights[left] < heights[right]:
                left += 1

            else: 
                right -= 1

            
        return largest 
            
