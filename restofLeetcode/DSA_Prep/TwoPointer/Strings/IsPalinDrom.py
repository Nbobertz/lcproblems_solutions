"""
Here we want to test if its a palindrom or not. Pretty simple stuff
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        #capture edge of nothing
        if not s:
            return True

        l,r = 0,len(s)-1

        while l<r:
            #logic for check on isalnum
            while s[l].isalnum() != True and l<r:
                l+=1
            while s[r].isalnum() != True and l<r:
                r-=1

            #now we are at two chars
            if s[l].lower() != s[r].lower():
                return False
            l+=1
            r-=1

        return True