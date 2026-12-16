class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        leftIndex = 0
        rightIndex = len(heights) -1
        maxArea = 0
        
        while leftIndex < rightIndex:
            width = rightIndex - leftIndex
            lHeight = heights[leftIndex]
            rHeight = heights[rightIndex]

            currArea = width * min(lHeight,rHeight)
            maxArea = max(maxArea, currArea)

            if lHeight <= rHeight:
                leftIndex += 1
            else:
                rightIndex -=1
            width -= 1
        
        return maxArea

