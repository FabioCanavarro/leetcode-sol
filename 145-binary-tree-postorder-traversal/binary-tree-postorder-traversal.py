# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        path = []
        if root is None:
            return path
    
        stack = [(root, False)]
    
        while stack:
            node, visited = stack.pop()
    
            if not visited:
                stack.append((node,True))
                if node.right != None:
                    stack.append((node.right,False))
                if node.left != None:
                    stack.append((node.left,False))
            else:
                if node not in path:
                    path.append(node.val)
        return path

 