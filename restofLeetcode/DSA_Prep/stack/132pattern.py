"""
Ok, this is anew one that is pretty good. Essentially we are reversing the array to find a mountain pattern. We will use a monotonic stack to pop down the entire way
This allows us to constantly compare the outer value
"""


class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        stack = []
        second = float('-inf')

        for n in nums[::-1]:
            if n < second:
                return True

            while stack and n > stack[-1]:
                second = stack.pop()

            stack.append(n)

        return False