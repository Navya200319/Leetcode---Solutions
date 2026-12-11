class Solution(object):
    def luckyNumbers(self, matrix):
        m = len(matrix)
        n = len(matrix[0])
        result = []
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == min(matrix[i]):
                    if matrix[i][j] == max(matrix[k][j] for k in range(m)):
                        result.append(matrix[i][j])
        return result
        