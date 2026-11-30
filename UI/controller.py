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
            importo = float(e.control.values)
        except TypeError:
            self._view.show_alert("Seleziona un numero valido")
            return

        grafo = self._model.costruisci_grafo(importo)
        numero_nodes = self._model.get_num_nodes()
        numero_edges = self._model.get_num_edges()
        edges = self._model.get_all_edges()

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Ci sono {numero_nodes} filiali presenti con {numero_edges} collegamenti, qui riportati:"))
        for edge in edges:
            self._view.lista_visualizzazione.controls.append(ft.Text(edge))

        self._view.update()
