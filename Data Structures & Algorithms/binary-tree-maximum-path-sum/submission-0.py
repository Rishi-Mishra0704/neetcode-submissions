# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = float("-inf")
        def depth(root):
            nonlocal best
            if not root:
                return 0
            
            left = max(depth(root.left), 0)
            right = max(depth(root.right), 0)
            best = max(best, root.val +right+left)
            return root.val + max(left, right)
        
        depth(root)
        return best