import sys

class Node:
    def __init__(self, leaf=False):
        self.leaf = leaf
        self.keys = []
        self.children = []

class TwoThreeFourTree:
    def __init__(self):
        self.root = Node(leaf=True)

    def search(self, key):
        """
        Searches for a key in the tree.
        """
        current = self.root
        while True:
            if key in current.keys:
                return True
            if current.leaf:
                return False
            
            # Find the child to traverse to
            idx = 0
            while idx < len(current.keys) and key > current.keys[idx]:
                idx += 1
            current = current.children[idx]

    def split_child(self, parent, index):
        """
        Splits a full child node (3 keys, 4 children) into two nodes.
        Pushes the middle key up to the parent.
        """
        node_to_split = parent.children[index]
        new_node = Node(leaf=node_to_split.leaf)
        
        # The middle key moves up
        mid_key = node_to_split.keys[1]
        
        # New node takes the right key(s)
        new_node.keys = node_to_split.keys[2:]
        
        # Original node keeps the left key(s)
        node_to_split.keys = node_to_split.keys[:1]
        
        # If not leaf, move corresponding children
        if not node_to_split.leaf:
            new_node.children = node_to_split.children[2:]
            node_to_split.children = node_to_split.children[:2]
            
        # Insert new child into parent
        parent.children.insert(index + 1, new_node)
        
        # Insert mid key into parent
        parent.keys.insert(index, mid_key)

    def insert(self, key):
        """
        Inserts a new key into the tree.
        """
        if self.root is None:
             self.root = Node(leaf=True)
             self.root.keys.append(key)
             return

        # If root is full, split it
        if len(self.root.keys) == 3:
            new_root = Node(leaf=False)
            new_root.children.append(self.root)
            self.split_child(new_root, 0)
            self.root = new_root
            
        self._insert_non_full(self.root, key)

    def _insert_non_full(self, node, key):
        if key in node.keys:
            print(f"Key {key} already exists.")
            return

        idx = len(node.keys) - 1
        
        if node.leaf:
            # Find location and insert
            node.keys.append(None) # Make space
            while idx >= 0 and key < node.keys[idx]:
                node.keys[idx + 1] = node.keys[idx]
                idx -= 1
            node.keys[idx + 1] = key
        else:
            # Find child
            while idx >= 0 and key < node.keys[idx]:
                idx -= 1
            idx += 1
            
            # Check if child is full
            if len(node.children[idx].keys) == 3:
                self.split_child(node, idx)
                if key > node.keys[idx]:
                    idx += 1
                    
            self._insert_non_full(node.children[idx], key)

    def traverse(self, node=None, level=0):
        if node is None:
            node = self.root
        print(f"Level {level}: {node.keys}")
        if not node.leaf:
            for child in node.children:
                self.traverse(child, level + 1)

# Complexity Analysis:
# --------------------
# Time Complexity:
#   Search: O(log n) - Base 2-4 logarithm, practically faster than base 2.
#   Insertion: O(log n) - Involves one pass down the tree, splitting nodes as needed.
# Space Complexity: O(n) - To store n keys.

# Sample Input for Testing:
# -------------------------
# Menu:
# 1. Insert
# 2. Search
# 3. Display
# 4. Exit
#
# Enter choice: 1
# Enter key to insert: 10
# Enter choice: 1
# Enter key to insert: 20
# Enter choice: 1
# Enter key to insert: 5
# Enter choice: 2
# Enter key to search: 20
# Output: Key 20 found.
# Enter choice: 2
# Enter key to search: 100
# Output: Key 100 not found.
# Enter choice: 3
# Output: Tree structure printed by levels.

def main():
    tree = TwoThreeFourTree()
    
    while True:
        print("\n--- 2-3-4 Tree Operations ---")
        print("1. Insert")
        print("2. Search")
        print("3. Display")
        print("4. Exit")
        
        try:
            choice = input("Enter your choice: ")
            
            if choice == '1':
                try:
                    val = int(input("Enter key to insert (integer): "))
                    tree.insert(val)
                    print(f"Inserted {val}")
                except ValueError:
                    print("Error: Please enter a valid integer.")
            
            elif choice == '2':
                try:
                    val = int(input("Enter key to search (integer): "))
                    if tree.search(val):
                        print(f"Key {val} FOUND in the tree.")
                    else:
                        print(f"Key {val} NOT FOUND in the tree.")
                except ValueError:
                    print("Error: Please enter a valid integer.")
            
            elif choice == '3':
                print("Tree Structure:")
                if tree.root.keys:
                    tree.traverse()
                else:
                    print("Tree is empty.")
                    
            elif choice == '4':
                print("Exiting...")
                break
            else:
                print("Invalid choice. Please try again.")
                
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
