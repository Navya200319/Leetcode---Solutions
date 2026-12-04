class Solution:
    def isPalindrome(self, n):
        s = str(n)[::-1]
        if str(n) == s:
            return True
        else:
            return False