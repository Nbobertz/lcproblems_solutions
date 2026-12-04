"""
Here we want to do two sum but with o(1) space comlpexity
"""


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #is this just two sum binary?

        #establish first pointer, then  binary to search the rst
        for i,n in enumerate(numbers):
            l,r = i+1,len(numbers)-1

            #capture remainder
            rem = target - n

            while l<=r:
                half = (l+r)//2

                #binary logic
                if numbers[half] < rem:
                    l = half+1
                elif numbers[half] > rem:
                    r = half-1
                elif numbers[half] == rem:
                    return [i+1,half+1]