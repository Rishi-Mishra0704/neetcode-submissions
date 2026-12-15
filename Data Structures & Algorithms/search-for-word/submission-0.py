class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        visited = set()

        def bt(r, c, i):
            if i == len(word):
                return True
            if (r < 0 or c < 0 or r >= rows or c >= cols
                    or (r, c) in visited
                    or board[r][c] != word[i]):
                return False

            visited.add((r, c))                 # choose
            found = (bt(r + 1, c, i + 1) or     # explore 4 directions
                    bt(r - 1, c, i + 1) or
                    bt(r, c + 1, i + 1) or
                    bt(r, c - 1, i + 1))
            visited.remove((r, c))              # unchoose
            return found

        for r in range(rows):
            for c in range(cols):
                if bt(r, c, 0):
                    return True
        return False