# Vadidate Binary Search Tree
# Definition for a binary tree node
# đây là 1 cây BST thõa mãn điều kiện đồng thời 
# node.left.val < node.val < node.right.val
# ý tưởng đây là dùng 1 hàm đệ quy
# trong hàm đệ quy sẽ kiểm tra điều kiện và 
# điều kiện dừng hàm đệ quy chính là khi gặp None tức là hết cây

class TreeNode :
    def __init__(self, val = 0, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right
from typing import Optional
class Solution :
    def isValidBST(self, root: Optional[TreeNode]) -> bool :
        def valid(node, minimum, maxinum):
            if not node :
                return True
            if node.val < minimum or node.val > maxinum :
                return False
            return valid(node.left,minimum,node.val) and valid(node.right,node.val,maxinum)
        return valid(root,float("-inf"),float('inf'))
     