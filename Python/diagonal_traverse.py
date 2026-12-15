class Solution(object):
    def findDiagonalOrder(self, mat):
        traverse = []
        m = len(mat)
        n = len(mat[0])
        i = 0
        j = 0
        direction = 1
        for k in range(m * n):
            traverse.append(mat[i][j])
            if direction == 1:
                if j == n-1:
                    i += 1
                    direction = -1
                elif i == 0:
                    j += 1
                    direction = -1
                else:
                    i -= 1
                    j += 1
            else:
                if i == m-1:
                    j += 1
                    direction = 1
                elif j == 0:
                    i += 1
                    direction = 1
                else:
                    i += 1
                    j -= 1
        return traverse