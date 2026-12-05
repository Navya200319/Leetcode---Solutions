from collections import Counter
class Solution(object):
    def exist(self, board, word):
        m, n = len(board), len(board[0])
        if len(word) > m * n:
            return False
        board_counts = Counter(ch for row in board for ch in row)
        word_counts = Counter(word)
        for ch, req in word_counts.items():
            if board_counts[ch] < req:
                return False
        if board_counts[word[-1]] < board_counts[word[0]]:
            word = word[::-1]
        def dfs(r, c, idx):
            if idx == len(word):
                return True
            if r < 0 or r >= m or c < 0 or c >= n or board[r][c] != word[idx]:
                return False
            saved = board[r][c]
            board[r][c] = "#"
            found = (
                dfs(r + 1, c, idx + 1)
                or dfs(r - 1, c, idx + 1)
                or dfs(r, c + 1, idx + 1)
                or dfs(r, c - 1, idx + 1)
            )
            board[r][c] = saved  # restore cell on backtrack
            return found
        for r in range(m):
            for c in range(n):
                if board[r][c] == word[0] and dfs(r, c, 0):
                    return True
        return False