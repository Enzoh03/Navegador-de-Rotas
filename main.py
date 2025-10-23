"""
main.py
Interface de linha de comando simples para gerenciar cidades (AVL) e grafos de bairros.
Fornece opções para:
- Cadastrar/Remover cidades
- Mostrar percursos (pre/in/post)
- Criar/editar grafos de uma cidade
- Executar BFS, DFS, Dijkstra
- Mostrar complexidades teóricas após operações
"""

from __future__ import annotations
from arvore_avl import AVLTree
from grafo import Graph
import sys
from typing import Dict

def show_complexity(operation: str):
    table = {
        "insercao_bst": "O(h) — pior caso O(n)",
        "insercao_avl": "O(log n)",
        "busca_bfs_dfs": "O(V + E)",
        "dijkstra": "O(E log V)",
    }
    print(f"Complexidade ({operation}): {table.get(operation,'—')}")

def pause():
    input("Pressione Enter para continuar...")

def main_loop():
    avl = AVLTree()
    # Cada cidade terá um grafo associado por id_key
    city_graphs: Dict[int, Graph] = {}

    def print_menu():
        print("\\n--- Sistema de Cidades e Rotas ---")
        print("1. Cadastrar cidade (id, nome)")
        print("2. Remover cidade (id)")
        print("3. Buscar cidade (id)")
        print("4. Mostrar percursos (pre/in/post)")
        print("5. Criar/editar grafo de cidade")
        print("6. Executar BFS/DFS/Dijkstra em cidade")
        print("7. Listar cidades (inorder)")
        print("0. Sair")

    while True:
        print_menu()
        try:
            opt = int(input("Escolha uma opção: "))
        except Exception:
            print("Opção inválida.")
            continue

        if opt == 0:
            print("Saindo...")
            break
        elif opt == 1:
            try:
                idk = int(input("ID da cidade (inteiro): "))
                name = input("Nome da cidade: ")
                avl.insert(idk, name)
                print(f"Cidade {name} ({idk}) cadastrada.")
                show_complexity("insercao_avl")
            except Exception as e:
                print("Erro:", e)
        elif opt == 2:
            try:
                idk = int(input("ID da cidade para remover: "))
                avl.remove(idk)
                if idk in city_graphs: del city_graphs[idk]
                print(f"Cidade {idk} removida (se existia).")
            except Exception as e:
                print("Erro:", e)
        elif opt == 3:
            try:
                idk = int(input("ID da cidade para buscar: "))
                node = avl.search(idk)
                print("Encontrado:" , node)
            except Exception as e:
                print("Erro:", e)
        elif opt == 4:
            print("Percursos:")
            print("Pre-order:")
            avl.preorder(lambda n: print(n))
            print("In-order:")
            avl.inorder(lambda n: print(n))
            print("Post-order:")
            avl.postorder(lambda n: print(n))
            pause()
        elif opt == 5:
            try:
                idk = int(input("ID da cidade para editar grafo: "))
                if avl.search(idk) is None:
                    print("Cidade não encontrada. Cadastre-a primeiro.")
                    continue
                g = city_graphs.get(idk, Graph(directed=False))
                while True:
                    print(f"--- Editando grafo da cidade {idk} ---")
                    print("1. Adicionar bairro (nome)")
                    print("2. Adicionar rua (bairro1, bairro2, peso)")
                    print("3. Mostrar vértices e arestas")
                    print("0. Voltar")
                    escolha = input("Escolha: ")
                    if escolha == "0":
                        break
                    if escolha == "1":
                        v = input("Nome do bairro: ")
                        g.add_vertex(v)
                        print("Bairro adicionado.")
                    elif escolha == "2":
                        a = input("bairro origem: ")
                        b = input("bairro destino: ")
                        w = float(input("peso (distância): "))
                        g.add_edge(a,b,w)
                        print("Rua adicionada.")
                    elif escolha == "3":
                        print("Vértices:", g.vertices())
                        print("Arestas:")
                        for u, lst in g.adj.items():
                            for v,w in lst:
                                print(f"{u} -> {v} (w={w})")
                    else:
                        print("Opção inválida.")
                city_graphs[idk] = g
            except Exception as e:
                print("Erro:", e)
        elif opt == 6:
            try:
                idk = int(input("ID da cidade para executar busca/rota: "))
                g = city_graphs.get(idk)
                if not g:
                    print("Grafo não encontrado para essa cidade.")
                    continue
                print("1. BFS\n2. DFS\n3. Dijkstra (caminho mínimo)")
                o = input("Escolha: ")
                if o == "1":
                    s = input("Vértice inicial: ")
                    print("Ordem BFS:", g.bfs(s))
                    show_complexity("busca_bfs_dfs")
                elif o == "2":
                    s = input("Vértice inicial: ")
                    print("Ordem DFS:", g.dfs(s))
                    show_complexity("busca_bfs_dfs")
                elif o == "3":
                    s = input("Origem: ")
                    t = input("Destino: ")
                    path = g.shortest_path(s,t)
                    if path:
                        print("Caminho mínimo:", path)
                    else:
                        print("Caminho não encontrado.")
                    show_complexity("dijkstra")
                else:
                    print("Opção inválida.")
            except Exception as e:
                print("Erro:", e)
        elif opt == 7:
            avl.inorder(lambda n: print(n))
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main_loop()
