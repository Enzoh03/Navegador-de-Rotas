"""
arvore_binaria.py
Implementação de uma Árvore Binária de Busca (BST) com operações básicas:
- insert
- search
- remove
- inorder, preorder, postorder (percursos recursivos)
Análise de complexidade: Inserção/Busca/Remoção: O(h) onde h é a altura da árvore.
Autor: Gerado por ChatGPT
"""

from __future__ import annotations
from typing import Optional, Callable, List, Any

class Node:
    def __init__(self, key: int, name: str = ""):
        self.key = key
        self.name = name
        self.left: Optional[Node] = None
        self.right: Optional[Node] = None

    def __repr__(self):
        return f"Node({self.key}, {self.name})"


class BinarySearchTree:
    def __init__(self):
        self.root: Optional[Node] = None

    def insert(self, key: int, name: str = "") -> None:
        """Insere um nó (key, name) na BST."""
        def _insert(node: Optional[Node], key: int, name: str) -> Node:
            if node is None:
                return Node(key, name)
            if key < node.key:
                node.left = _insert(node.left, key, name)
            elif key > node.key:
                node.right = _insert(node.right, key, name)
            else:
                # chave já existe: atualiza nome
                node.name = name
            return node
        self.root = _insert(self.root, key, name)

    def search(self, key: int) -> Optional[Node]:
        """Procura uma chave na BST."""
        node = self.root
        while node:
            if key == node.key:
                return node
            node = node.left if key < node.key else node.right
        return None

    def _find_min(self, node: Node) -> Node:
        while node.left:
            node = node.left
        return node

    def remove(self, key: int) -> None:
        """Remove nó com chave key, se existir."""
        def _remove(node: Optional[Node], key: int) -> Optional[Node]:
            if node is None:
                return None
            if key < node.key:
                node.left = _remove(node.left, key)
            elif key > node.key:
                node.right = _remove(node.right, key)
            else:
                # encontrado
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                # dois filhos: substituir pelo sucessor (mínimo da direita)
                successor = self._find_min(node.right)
                node.key, node.name = successor.key, successor.name
                node.right = _remove(node.right, successor.key)
            return node
        self.root = _remove(self.root, key)

    # Percursos recursivos
    def inorder(self, visit: Callable[[Node], Any]) -> None:
        def _in(node: Optional[Node]):
            if not node: return
            _in(node.left)
            visit(node)
            _in(node.right)
        _in(self.root)

    def preorder(self, visit: Callable[[Node], Any]) -> None:
        def _pre(node: Optional[Node]):
            if not node: return
            visit(node)
            _pre(node.left)
            _pre(node.right)
        _pre(self.root)

    def postorder(self, visit: Callable[[Node], Any]) -> None:
        def _post(node: Optional[Node]):
            if not node: return
            _post(node.left)
            _post(node.right)
            visit(node)
        _post(self.root)


if __name__ == "__main__":
    # Pequeno teste
    bst = BinarySearchTree()
    for k, n in [(50,"CidadeA"), (30,"CidadeB"), (70,"CidadeC"), (20,"D"), (40,"E"), (60,"F"), (80,"G")]:
        bst.insert(k, n)
    print("Inorder:")
    bst.inorder(lambda node: print(node))
