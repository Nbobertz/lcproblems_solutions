"""
Here we want to find the next greater element in the array at each index point

its a classic monotonic stack prlbem
"""

class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        stack = []
        hm = {}

        for i, n in enumerate(nums2):
            if not stack:
                stack.append((n, i))

            elif n <= stack[-1][0]:
                stack.append((n, i))

            elif n > stack[-1][0]:
                while stack and n > stack[-1][0]:
                    tmp = stack.pop()
                    hm[tmp[0]] = n

                stack.append((n, i))

        # Capture the remaining elements
        for n, i in stack:
            hm[n] = -1

        # Now do a lookup
        answer = []
        for n in nums1:
            answer.append(hm[n])

        return answer