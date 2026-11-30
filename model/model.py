from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """

        #azzero il grafo precedente, altrimenti ogni volta che rischiaccio "analizza filiali" mi mantiene i collegamenti di prima
        self.G = nx.Graph()

        filiali = DAO.get_filiali()
        for filiale in filiali:
            self.G.add_node(filiali[filiale].id)

        bonifici = DAO.get_bonifici()
        for bonifico in bonifici:
            if (bonifici[bonifico].id_filiale_origine != bonifici[bonifico].id_filiale_destinazione and not self.G.has_edge(bonifici[bonifico].id_filiale_origine, bonifici[bonifico].id_filiale_destinazione)):
                valor_medio = self.get_valor_medio(bonifici[bonifico].id_filiale_origine, bonifici[bonifico].id_filiale_destinazione)
                if valor_medio >= threshold:
                    self.G.add_edge(bonifici[bonifico].id_filiale_origine, bonifici[bonifico].id_filiale_destinazione, peso = valor_medio)

    def get_valor_medio(self, id_filiale_origine, id_filiale_destinazione):
        valore_tot = 0
        n = 0
        bonifici = DAO.get_bonifici()
        for bonifico in bonifici:
            if (bonifici[bonifico].id_filiale_origine == id_filiale_origine and bonifici[bonifico].id_filiale_destinazione == id_filiale_destinazione) or (bonifici[bonifico].id_filiale_origine == id_filiale_destinazione and bonifici[bonifico].id_filiale_destinazione == id_filiale_origine):
                valore_tot += bonifici[bonifico].importo
                n += 1

        if n !=0:
            valore_medio = valore_tot/n
        else:
            valore_medio = 0

        return valore_medio


    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        n_edges = len(self.G.edges())
        return n_edges

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        n_nodes = len(self.G.nodes())
        return n_nodes

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        edges = []
        filiali = DAO.get_filiali()

        for edge in self.G.edges():
            f1 = filiali[edge[0]]
            f2 = filiali[edge[1]]
            valore = self.G[edge[0]][edge[1]]["peso"]
            collegamento = [f1.nome, f1.provincia, f2.nome, f2.provincia, valore]
            edges.append(collegamento)

        return edges

