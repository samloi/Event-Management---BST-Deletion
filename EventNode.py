class EventNode:
    def __init__(self, key, val, leftChild=None, rightChild=None, parent=None):
        self.date = key
        self.eventinfo = val
        self.left = leftChild
        self.right = rightChild
        self.parent = parent 

    def has_left_child(self):
        return self.left is not None

    def has_right_child(self):
        return self.right is not None 

    def is_left_child(self):
        return self.parent and self.parent.left == self

    def is_right_child(self):
        return self.parent and self.parent.right == self 

    def is_root(self):
        return not self.parent 

    def is_leaf(self):
        return not (self.left or self.right)

    def has_any_children(self):
        return self.left or self.right 

    def has_both_children(self):
        return self.left and self.right 

    def update_node_data(self, key, value, lc, rc):
        self.date = key
        self.eventinfo = value
        self.left = lc
        self.right = rc 
        if self.has_left_child():
            self.left.parent = self
        if self.has_right_child():
            self.right.parent = self

    def find_min_successor(self):
        # the smallest child in the right subtree - not doing the other case
        if self.right:
            current = self.right
            while current.has_left_child():
                current = current.left
            return current

    def splice_out(self):
        # if the node is a leaf
        if self.is_leaf():
            if self.is_left_child():
                self.parent.left = None
            else:
                self.parent.right = None
        elif self.has_any_children():
            # in the BST deletion the node that is being
            # spliced out is the left node (the min value)
            # and should have only the right child
            """ # NOT USING THIS CODE FROM THE BOOK, refer to it to fill out the code at the bottom
            if self.left:
                if self.is_left_child():
                    self.parent.left = self.left
                else:
                    self.parent.right = self.left
                self.left.parent = self.parent
            else:
                if self.is_left_child():
                    self.parent.left = self.right
                else:
                    self.parent.right = self.right
                self.right.parent = self.parent
            """
            self.parent.left = self.right
            self.right.parent = self.parent 