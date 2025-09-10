#################
#               #
# Problem Set 0 #
#               #
#################


#
# Setup
#
class BinaryTree:
    def __init__(self, root):
        """
        :param root: the root of the binary tree
        """
        self.root: BTvertex = root
 
class BTvertex:
    def __init__(self, key):
        """
        :param: the key associated with the vertex of the binary tree
        """
        self.parent: BTvertex = None
        self.left: BTvertex = None
        self.right: BTvertex = None
        self.key: int = key
        self.size: int = None


#
# Problem 1a
#

# Input: BTvertex v, the root of a BinaryTree of size n
# Output: Up to you
# Side effect: sets the size of each vertex n in the
# ... tree rooted at vertex v to the size of that subtree
# Runtime: O(n)
def calculate_sizes(v):
    # If theres no node, we can't calculate anything
    if v is None:
        return 0
    # Calculate sizes of subtrees recursively
    left_size = calculate_sizes(v.left)
    right_size = calculate_sizes(v.right)
    # Add the left and right subtrees together along with the root node
    v.size = 1 + left_size + right_size
    return v.size
pass 


#
# Problem 1c
#

# Input: a positive integer t, 
# ...BTvertex v, the root of a BinaryTree of size n >= 1
# Output: BTvertex, descendent of v such that its size is between 
# ... t and 2t (inclusive)
# Runtime: O(h) 


def FindDescendantOfSize(t, v):
    # If theres no node, we can't find the size
    if v is None:
        return None
    
    # If the current node satisfies the conditions, it should be returned
    if t <= v.size <= 2 * t:
        return v
    
    # Go to either the right or left subtree based on where the desired node will be
    if v.left and v.left.size >= t:
        return FindDescendantOfSize(t, v.left)
    elif v.right and v.right.size >= t:
        return FindDescendantOfSize(t, v.right)
    
    # If neither child has size >= t, return v as this is likely the smallest recursion
    return v