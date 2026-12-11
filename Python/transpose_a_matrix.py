class Solution(object):
    def transpose(self, matrix):
        transpose = list(zip(*matrix))
        return transpose
        
        