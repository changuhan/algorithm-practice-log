# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None # if root does not have leaf return nothing 

        tmp = root.left # temp val for root.left
        root.left = root.right # switch 
        root.right = tmp # switch agian

        left = self.invertTree(root.left) # recursion I don;t know how this happens like I cannot think of this process in my brain
        right = self.invertTree(root.right)

        return root
