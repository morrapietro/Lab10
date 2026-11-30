from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
        self._dizionario_filiali = {}

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()
        self._dizionario_filiali.clear()

        filiali = DAO.read_all_filiali()
        for filiale in filiali:
            self._dizionario_filiali[filiale.id] = filiale
            self.G.add_node(filiale)

        collegamenti = DAO.read_collegamenti()
        for collegamento in collegamenti:
            importo_medio = collegamento.somma_importi / collegamento.num_bonifici
            if importo_medio >= threshold:
                self.G.add_edge( self._dizionario_filiali[collegamento.filiale_a] , self._dizionario_filiali[collegamento.filiale_b] , weight = importo_medio)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        num_edges = len(self.G.edges())
        return num_edges

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        num_nodes = len(self.G.nodes())
        return num_nodes

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        complete_edges = self.G.edges(data=True)
        return complete_edges