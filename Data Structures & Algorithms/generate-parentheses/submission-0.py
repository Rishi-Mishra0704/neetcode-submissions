class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []

        def bt(path, open_count, close_count):
            if len(path) == 2 * n:
                result.append("".join(path))
                return
            if open_count < n:
                path.append("(")
                bt(path, open_count + 1, close_count)
                path.pop()
            if close_count < open_count:
                path.append(")")
                bt(path, open_count, close_count + 1)
                path.pop()

        bt([], 0, 0)
        return result