# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def evaluateTree(self, root: TreeNode | None) -> bool:
        
        def idktraversal(x):
            if (x.left == None) and (x.right == None):
                if x.val == 0:
                    return False
                return True
            if x.left == None:
                return idktraversal(x.right)
            if x.right == None:
                return idktraversal(x.left)

            l = idktraversal(x.left)
            r = idktraversal(x.right)

            if x.val == 2:
                return l or r
            if x.val == 3:
                return l and r
        return idktraversal(root)