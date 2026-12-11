class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(root):
    def check(node, min_val, max_val):
        if node is None:
            return True

        if node.val <= min_val or node.val >= max_val:
            return False

        return (check(node.left, min_val, node.val) and
                check(node.right, node.val, max_val))

    return check(root, float('-inf'), float('inf'))



root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)

print("Чи є дерево коректним BST:", is_valid_bst(root))
