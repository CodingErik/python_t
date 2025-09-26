from typing import Optional
import unittest

class TreeNode:
    def __init__(
        self, 
        val: Optional[int|None] = None, 
        left: Optional["TreeNode"] = None, 
        right: Optional["TreeNode"] = None
    ):
        self.val = val
        self.left = left
        self.right = right
    
    def in_order(self, root:Optional["TreeNode"]) -> None: 
        if not root: return
        print(root.val, end=" ")
        self.in_order(root.left)
        self.in_order(root.right)
        
class Solution:

    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        # base cases for the recursion
        if (root == None): 
            print(f'value was not found')
            return None
        if (val == root.val): 
            print(f'found the val in the tree, {root.val}')
            return root

        if (val < root.val):
            return self.searchBST(root.left, val)
        else:
            return self.searchBST(root.right, val)
        
my_tree = TreeNode(
    val=6,
    left=TreeNode(4, TreeNode(1), TreeNode(5)),
    right=TreeNode(7)
)

search = Solution()


tests = [
    (6,6),
    (10,None),
    (4,4),
    (1,1)
]

for val, expected in tests:
    tree_node = search.searchBST(my_tree, val)
    
    if expected is None:
        assert tree_node is None
    
    else:
        assert tree_node is not None
        assert tree_node.val == expected
        
        
###################################################################################################################
###################################################################################################################
###################################################################################################################
###################################################################################################################
###################################################################################################################
###################################################################################################################

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        # base cases for the recursion
        if (root == None): return None
        if (val == root.val): return root

        if (val < root.val): return self.searchBST(root.left, val)
        else: 
            return self.searchBST(root.right, val)