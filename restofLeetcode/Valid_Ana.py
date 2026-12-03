"""
Here we want to see if two stinrgs are valida anagrams of each other
"""
def test():
    # two hm approach, o(n)

    if len(s) != len(t):
        return False

    hm = {}

    for char in s:
        if char in hm:
            hm[char] += 1
        elif char not in hm:
            hm[char] = 1

    for char in t:
        if char not in hm:
            return False
        else:
            hm[char] -= 1
            if hm[char] == 0:
                del hm[char]
    return True