# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution(object):
    def isBalanced(self, root):
        """
        The idea here is to check if height difference between left and right subtree exceeds 1, we return -1.
        Otherwise, we return the height.
        """
        def height(node):
            if not node:
                return 0

            left = height(node.left)
            right = height(node.right)

            # Check if either subtree is unbalanced
            if left == -1 or right == -1:
                return -1

            # Check height difference
            if abs(left - right) > 1:
                return -1

            return max(left, right) + 1

        return height(root) != -1
