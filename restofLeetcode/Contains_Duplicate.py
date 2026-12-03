"""
Another pretty easy one, here we just want to scan and see if it contains duplicates or something

"""

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        hm = {}

        for x in nums:
            if x in hm:
                return True

            hm[x] = 1
        return False