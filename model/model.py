from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self._id_map = {}
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()

        if not self._nodes:
            self._nodes = DAO.get_all_filiali()
            self._id_map = {f.id: f for f in self._nodes}
        if not self._edges:
            self._edges = DAO.get_all_collegamenti()

        self.G.add_nodes_from(self._nodes)

        for c in self._edges:
            if c.valore >= threshold:
                u = self._id_map[c.id_filiale_1]
                v = self._id_map[c.id_filiale_2]
                self.G.add_edge(u, v, weight=c.valore)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return list(self.G.edges(data=True))
