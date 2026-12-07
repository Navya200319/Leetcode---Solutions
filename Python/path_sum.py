class Solution(object):
    def hasPathSum(self, root, targetSum):
        if not root:
            return False
        rem=targetSum-root.val
        if not root.left and not root.right:
            return rem==0
        left_ok=self.hasPathSum(root.left,rem)
        right_ok=self.hasPathSum(root.right,rem)
        return left_ok or right_ok