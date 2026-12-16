class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")":"(", "]": "[", "}":"{"}
        stk = []

        for ch in s:
            if ch in pairs:
                if not stk or stk[-1] != pairs[ch]:
                    return False
                stk.pop()
            else:   
                stk.append(ch)
        
        return len(stk) == 0