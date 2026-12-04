"""
Here we want to reverse a string as it comes in, constraint is o(1) space complexity
"""


class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        l, r = 0, len(s) - 1

        while l < r:
            ss = s[l]
            s[l] = s[r]
            s[r] = ss
            l += 1
            r -= 1
