# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        stack = [(root, False)]
        height = {}
        diameter = {}
        
        while stack:
            node, visited = stack.pop()
        
            if not visited:
                stack.append((node, True))
                if node.left != None:
                    stack.append((node.left, False))
                if node.right != None:
                    stack.append((node.right, False))
            else:
                l = height.get(node.left,0)
                r = height.get(node.right,0)
                if l > r:
                    height[node] = l + 1
                else:
                    height[node] = r + 1
                diameter[node] = l + r
        return max(diameter.values())
        
 