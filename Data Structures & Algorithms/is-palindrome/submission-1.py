class Solution:
    def isPalindrome(self, s: str) -> bool:
        sClean = ''.join(c.lower() for c in s if c.isalnum())
        left = 0
        right = len(sClean) - 1

        while left < right:
            if sClean[left] != sClean[right]:
                return False
            left += 1
            right -= 1
        return True