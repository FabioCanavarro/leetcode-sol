# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        def dfs(node,key):
            if node is None:
                return None

            if key == node.val:
                if (node.left is None) and (node.right is None):
                    return None
                elif (node.left is None): 
                    return node.right
                elif (node.right is None): 
                    return node.left
                else:
                    a = node.right
                    while a.left:
                        a = a.left
                    node.val = a.val
                    node.right = dfs(node.right,node.val)
                    return node

            if key > node.val:
                node.right = dfs(node.right,key)
            if key < node.val:
                node.left = dfs(node.left,key)
            return node
        return dfs(root,key) 
        