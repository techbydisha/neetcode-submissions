
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        print(len(nums))

        while lo <= hi:
            midIndex = (lo+hi) // 2
            value = nums[midIndex]
            if value == target:
                return midIndex
            elif value > target:
                hi = midIndex -1
            else:
                lo = midIndex + 1 
        
        return -1