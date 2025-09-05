print("Phone book App")

class Node:
    def __init__(self,word):
        self.word = word
        self.left = None
        self.right = None
class bst:
    total_names = 0
    def __init__(self):
        self.root = None
    def insert(self,word):
        if not self.root:
            self.root = Node(word)
        else:
            self._insert_recursive(self.root,word)
        bst.total_names+=1
    def _insert_recursive(self,node,word):
        if word < node.word:
            if node.left is None:
                node.left = Node(word)
            else:
                self._insert_recursive(node.left,word)
        else:
            if node.right is None:
                node.right = Node(word)
            else:
                self._insert_recursive(node.right,word)
    def search(self,word):
        return self._search_recursive(self.root,word)
    def _search_recursive(self,node,word):
        if not node or node.word == word:
            return node is not None
        if word < node.word:
            return self._search_recursive(node.left,word)
        return self._search_recursive(node.right,word)
    def display_inorder(self):
        result = []
        self._inorder_recursive(self.root,result)
        return result
    def _inorder_recursive(self,node,result):
        if node:
            self._inorder_recursive(node.left,result)
            result.append(node.word)
            self._inorder_recursive(node.right,result)
    def display_preorder(self):
        result = []
        self._preorder_recursive(self.root,result)
        return result
    def _preorder_recursive(self,node,result):
        if node:
            result.append(node.word)
            self._preorder_recursive(node.left,result)
            self._preorder_recursive(node.right,result)
    def display_postorder(self):
        result = []
        self._postorder_recursive(self.root,result)
        return result
    def _postorder_recursive(self,node,result):
        if node:
            self._postorder_recursive(node.left,result)
            self._postorder_recursive(node.right,result)
            result.append(node.word)


bst1 = bst()
while True:
    action = input("Enter action ('Add','Search','Inorder','Preorder','Postorder','Quit'): ").strip().lower()
    if action == 'quit':
        print("Goodbye")
        print(f"Total names: {bst.total_names}")
        break
    elif action == 'add':
        name = input("Enter name: ").strip()
        if name.isalpha():
            bst1.insert(name)
            print(f"Added: {name}")
        else:
            print("Invalid name")
    elif action == 'search':
        name = input("Enter name to search: ").strip()
        if bst1.search(name):
            print(f"{name} found in dictionary")
        else:
            print("Name not found")
    elif action == 'inorder':
        names = bst1.display_inorder()
        print(f"Inorder: {name}")
    elif action == 'preorder':
        names = bst1.display_preorder()
        print(f"Preorder: {names}")
    elif action == 'postorder':
        names = bst1.display_postorder()
        print(f"Postorder: {names}")
    else:
        print("Invalid action")