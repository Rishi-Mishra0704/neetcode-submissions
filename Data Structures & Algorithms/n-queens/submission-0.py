class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        result = []
        board = [["."] * n for _ in range(n)]
        cols = set()
        diag = set()       # r - c
        anti_diag = set()  # r + c

        def bt(r):
            if r == n:
                result.append(["".join(row) for row in board])
                return
            
            for c in range(n):
                if c in cols or (r-c) in diag or (r+c) in anti_diag:
                    continue
                
                cols.add(c)
                diag.add(r-c)
                anti_diag.add(r+c)
                board[r][c] = "Q"

                bt(r+1)

                # unchoose
                cols.remove(c)
                diag.remove(r - c)
                anti_diag.remove(r + c)
                board[r][c] = "."
        bt(0)
        return result