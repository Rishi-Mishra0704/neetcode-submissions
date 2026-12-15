class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []

        def isPal(sub):
            return sub == sub[::-1]
        
        def bt(start, path):
            if start == len(s):
                result.append(path[:])
                return
            
            for i in range(start, len(s)):
                piece = s[start:i+1]
                if not isPal(piece):
                    continue
                path.append(piece)
                bt(i+1, path)
                path.pop()
        
        bt(0,[])
        return result