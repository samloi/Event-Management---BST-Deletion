#EventTree.py

from EventNode import EventNode

class EventTree:
    def __init__(self):
        self.root = None # A BST just needs a reference to the root node
        self.size = 0 # Keeps track of number of nodes

    def length(self):
        return self.size

    def put(self,key,val):
        if self.root:
            self._put(key, val, self.root)
        else: # there's no root, so add the first node
            self.root = EventNode(key, val)
        self.size = self.size+ 1

    # helper method to recursively walk down the tree
    def _put(self, key, val, currentNode):
        if key < currentNode.date:
            if currentNode.has_left_child(): # check if there's already a smaller node
                self._put(key,val,currentNode.left)
            else: # no smaller node exist, so create a new one
                currentNode.left = EventNode(key,val,parent=currentNode)
        else: # need to add to the right subtree
            if currentNode.has_right_child():
                self._put(key,val,currentNode.right)
            else:
                currentNode.right = EventNode(key,val,parent=currentNode)


    def get(self,key): # returns eventinfo for key if it exists
        if self.root:
            res = self._get(key,self.root)
            if res:
                return res.eventinfo
        # otherwise, returns None

    # helper method to recursively walk down the tree
    def _get(self,key,currentNode): 
            if not currentNode:
                return None
            elif currentNode.date == key:
                return currentNode
            elif key < currentNode.date:
                return self._get(key,currentNode.left)
            else:
                return self._get(key,currentNode.right)

    def delete(self,key):
        if self.size > 1:
            nodeToRemove = self._get(key,self.root)
            if nodeToRemove:
                self.remove(nodeToRemove) # remove modifies the tree
                self.size = self.size-1
            else:
                return 'KeyError'
        elif self.size == 1 and self.root.___ == key:
            self.root = None
            self.size = self.size - 1
        else:
            return 'KeyError'


    # Used to remove the node and account for BST deletion cases
    def remove(self, currentNode):
        # Case 1: Node to remove is leaf
        if currentNode.is_leaf():
            if currentNode == currentNode.parent.left:
                currentNode.parent.left = None
            else:
                currentNode.parent.right = None

        # Case 2: Node to remove has one child
        elif not currentNode.has_both_children():
            # Node has leftChild
            if currentNode.has_both_children():
                if currentNode.is_left_child():
                    currentNode.left.parent = currentNode.parent
                    currentNode.parent.left = currentNode.left
                elif currentNode.is_right_child():
                    currentNode.left.parent = currentNode.parent
                    currentNode.parent.right = currentNode.left
                else: # currentNode is the Root with the left child
                    currentNode.update_node_data(currentNode.left.date,
                            currentNode.left.eventinfo,
                            currentNode.left.left,
                            currentNode.left.right)            
            # Node has rightChild
            else:
                if currentNode.is_left_child():
                    currentNode.right.parent = currentNode.parent
                    currentNode.parent.left = currentNode.right
                elif currentNode.is_right_child():
                    currentNode.right.parent = currentNode.parent
                    currentNode.parent.right = currentNode.right
                else: # currentNode is the Root with the right child
                    currentNode.update_node_data(currentNode.right.date,
                            currentNode.right.eventinfo,
                            currentNode.right.left,
                            currentNode.right.right)

        else:
            # Case 3: Node to remove has both children
            # Need to find the successor, remove successor, and
            # replace currentNode with successor's data / eventinfo
            succ = currentNode.find_min_successor()
            succ.splice_out()
            currentNode.date = succ.date
            currentNode.eventinfo = succ.eventinfo

    def inorder(self):
        result = ""
        if self.root:
            result += ...
        return result

    def _inorder(self, node):
        if node == None:
            return ""
        else:
            return ...

def show_tree(node):
    import sys
    from io import StringIO
    old_stdout = sys.stdout
    sys.stdout = StringIO()

    if node is None:
        print("No events in the tree.")
    else:
        print("Showing Tree Representation of Events\n")
        _print_tree(node, 0, "")
        print("\nEnd of the event listing. \n")
    print("\n" + "="*50 + "\n")
    contents = sys.stdout.getvalue()
    sys.stdout = old_stdout
    print(contents)

def _print_tree(node, level, position):
    if node is not None:
        _print_tree(node.right, level + 1, position + "R")
        event_details = f"{node.date} : {node.eventinfo}"
        print("   " * level + f"|---- (Level {level}) {position if position else '*'} \n{event_details}")
        _print_tree(node.left, level + 1, position + "L")

if __name__ == "__main__":
    tree = EventTree()
    # Adding some events
    tree.put("0704", "Independence Day")
    tree.put("0607", "Final day of S24 instruction")
    tree.put("0616", "Commencement")
    tree.put("0101", "New Year's Day")
    tree.put("1225", "Christmas Day")
    tree.put("1031", "Halloween")
    tree.put("0317", "St. Patrick's Day")
    
    # Displaying the initial tree
    show_tree(tree.root)
    """
Showing Tree Representation of Events

   |---- (Level 1) R 
1225 : Christmas Day
      |---- (Level 2) RL 
1031 : Halloween
|---- (Level 0) * 
0704 : Independence Day
      |---- (Level 2) LR 
0616 : Commencement
   |---- (Level 1) L 
0607 : Final day of S24 instruction
         |---- (Level 3) LLR 
0317 : St. Patrick's Day
      |---- (Level 2) LL 
0101 : New Year's Day

End of the event listing. 
    """

    tree.delete("0704")
    show_tree(tree.root)
    """
Showing Tree Representation of Events

   |---- (Level 1) R 
1225 : Christmas Day
|---- (Level 0) * 
1031 : Halloween
      |---- (Level 2) LR 
0616 : Commencement
   |---- (Level 1) L 
0607 : Final day of S24 instruction
         |---- (Level 3) LLR 
0317 : St. Patrick's Day
      |---- (Level 2) LL 
0101 : New Year's Day

End of the event listing.
    """