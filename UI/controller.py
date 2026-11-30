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
            importo = float(self._view.importo_medio_minimo.value)
        except ValueError:
            self._view.show_alert("Seleziona un importo valido")
            return

        if importo < 0:
            self._view.show_alert("Inserisci un importo positivo")
            return

        self._model.costruisci_grafo(importo)

        numero_nodes = self._model.get_num_nodes()
        numero_edges = self._model.get_num_edges()
        edges = self._model.get_all_edges()

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di filiali: {numero_nodes} "))
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di collegamenti: {numero_edges} "))

        n=1
        for edge in edges:
            [nome1, prov1, nome2, prov2, valore] = edge
            self._view.lista_visualizzazione.controls.append(ft.Text(f"{n}) [{nome1} ({prov1}) -> {nome2} ({prov2})] -- Importo medio per bonifico: € {valore:.2f} "))
            n+=1

        self._view.update()
