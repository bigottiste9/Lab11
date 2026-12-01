import networkx as nx
from database.dao import DAO
from model.stazione import Stazione


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.stazioni = {}

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        """
        self.G.clear()
        self.stazioni.clear()
        tratte = DAO.get_tratte(year)
        for t in tratte:
            #recupero o creo la prima stazione
            id1= t[0]
            if id1 not in self.stazioni:
                self.stazioni[id1] = Stazione(
                    t[0], t[1], t[2], t[3], t[4], t[5]
                )
            s1= self.stazioni[id1]
            #recupero o creo la seconda stazione
            id2 = t[6]
            if id2 not in self.stazioni:
                self.stazioni[id2] = Stazione(
                    t[6], t[7], t[8], t[9], t[10], t[11]
                )
            s2 = self.stazioni[id2]

            #creo il collegamento tra le due stazioni
            self.G.add_edge(s1, s2)


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable_bfs_tree(self, start):
        #ricerca delle stazioni raggiungibili tramite bfs
        if start not in self.G:
            return []
        tree = nx.bfs_tree(self.G, start)
        return list(tree.nodes())[1:]

    def get_reachable_dfs_tree(self, start):
        #ricerca delle stazioni raggiungibili tramite DFS
        if start not in self.G:
            return []
        tree = nx.dfs_tree(self.G, start)
        return list(tree.nodes())[1:]

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        raggiungibili_bfs = self.get_reachable_bfs_tree(start)
        raggiungibili_dfs = self.get_reachable_dfs_tree(start)
        #verifico che entrambi gli algoritmi trovino gli stessi nodi
        if set(raggiungibili_bfs) != set(raggiungibili_dfs):
            raise RuntimeError("Errore nel confronto tra BFS e DFS")
        return raggiungibili_bfs
