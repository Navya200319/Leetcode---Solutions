from collections import Counter
class Solution(object):
    def firstUniqChar(self, s):
        count = Counter(s)
        for i,x in enumerate(s):
            if count[x]==1:
                return i
        return -1