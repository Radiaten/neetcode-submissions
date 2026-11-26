class Solution:

    def xox(self, z):

        f = {}

        for char in z:
            if char in f:
                f[char] += 1
            else:
                f[char] = 1
        
        return f

    def isAnagram(self, s: str, t: str) -> bool:
        
        f1 = self.xox(s)
        f2 = self.xox(t)

        return f1 == f2
