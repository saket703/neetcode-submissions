# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        ans=True
        def same(t1,t2):
            if t1==None and t2==None:
                return
            nonlocal ans
            if  t1 is None or t2 is None or t1.val!=t2.val :
                ans=False
                return
            same(t1.left,t2.left)
            same(t1.right,t2.right)
        same(p,q)
        return ans

