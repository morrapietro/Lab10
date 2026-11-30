import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        try:
            importo_inserito = float(self._view.importo_medio_minimo.value)

        except ValueError:
            self._view.show_alert("Bisogna inserire un numero")
            return

        self._model.costruisci_grafo(importo_inserito)

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di filiali: {self._model.get_num_nodes()}"))
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di collegamenti: {self._model.get_num_edges()}"))

        i = 1
        for f1, f2, dati in self._model.get_all_edges():
            self._view.lista_visualizzazione.controls.append(ft.Text(f"{i}) {f1} -> {f2} - Importo medio: € {dati['weight']:.2f}"))
            i += 1

        self._view.update()
