"""
arvore_avl.py
Implementação de Árvore AVL estendendo a BST com rotações e rebalanceamento.
Complexidade: O(log n) para busca, inserção e remoção.
"""

from __future__ import annotations
from typing import Optional, Callable, Any
from arvore_binaria import Node  # re-use Node dataclass-style
# Note: importing Node from arvore_binaria creates a dependency but keeps Node simple.

class AVLNode(Node):
    def __init__(self, key: int, name: str = ""):
        super().__init__(key, name)
        self.height: int = 1

    def __repr__(self):
        return f"AVLNode({self.key}, h={self.height})"


class AVLTree:
    def __init__(self):
        self.root: Optional[AVLNode] = None

    def _height(self, node: Optional[AVLNode]) -> int:
        return node.height if node else 0

    def _update_height(self, node: AVLNode) -> None:
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _balance_factor(self, node: AVLNode) -> int:
        return self._height(node.left) - self._height(node.right)

    def _rotate_right(self, y: AVLNode) -> AVLNode:
        x = y.left
        assert isinstance(x, AVLNode)
        T2 = x.right
        x.right = y
        y.left = T2
        self._update_height(y)
        self._update_height(x)
        return x

    def _rotate_left(self, x: AVLNode) -> AVLNode:
        y = x.right
        assert isinstance(y, AVLNode)
        T2 = y.left
        y.left = x
        x.right = T2
        self._update_height(x)
        self._update_height(y)
        return y

    def _rebalance(self, node: AVLNode) -> AVLNode:
        self._update_height(node)
        bf = self._balance_factor(node)
        # Left heavy
        if bf > 1:
            if self._balance_factor(node.left) < 0:
                # Left-Right
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        if bf < -1:
            if self._balance_factor(node.right) > 0:
                # Right-Left
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        return node

    def insert(self, key: int, name: str = "") -> None:
        def _insert(node: Optional[AVLNode], key: int, name: str) -> AVLNode:
            if node is None:
                return AVLNode(key, name)
            if key < node.key:
                node.left = _insert(node.left, key, name)
            elif key > node.key:
                node.right = _insert(node.right, key, name)
            else:
                node.name = name
                return node
            return self._rebalance(node)
        self.root = _insert(self.root, key, name)

    def search(self, key: int) -> Optional[AVLNode]:
        node = self.root
        while node:
            if key == node.key: return node
            node = node.left if key < node.key else node.right
        return None

    def _find_min(self, node: AVLNode) -> AVLNode:
        while node.left:
            node = node.left
        return node

    def remove(self, key: int) -> None:
        def _remove(node: Optional[AVLNode], key: int) -> Optional[AVLNode]:
            if node is None: return None
            if key < node.key:
                node.left = _remove(node.left, key)
            elif key > node.key:
                node.right = _remove(node.right, key)
            else:
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                successor = self._find_min(node.right)
                node.key, node.name = successor.key, successor.name
                node.right = _remove(node.right, successor.key)
            return self._rebalance(node) if node else None
        self.root = _remove(self.root, key)

    # Percursos reaproveitando lógica similar à BST
    def inorder(self, visit: Callable[[AVLNode], Any]) -> None:
        def _in(node: Optional[AVLNode]):
            if not node: return
            _in(node.left)
            visit(node)
            _in(node.right)
        _in(self.root)

    def preorder(self, visit: Callable[[AVLNode], Any]) -> None:
        def _pre(node: Optional[AVLNode]):
            if not node: return
            visit(node)
            _pre(node.left)
            _pre(node.right)
        _pre(self.root)

    def postorder(self, visit: Callable[[AVLNode], Any]) -> None:
        def _post(node: Optional[AVLNode]):
            if not node: return
            _post(node.left)
            _post(node.right)
            visit(node)
        _post(self.root)


if __name__ == "__main__":
    avl = AVLTree()
    for k in [10,20,30,40,50,25]:
        avl.insert(k, f"City{k}")
    print("Inorder AVL:")
    avl.inorder(lambda n: print(n))
