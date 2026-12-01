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
        testo = self._view.importo_medio_minimo.value
        if testo is None or testo.strip() == "":
            self._view.show_alert("Inserire un importo medio minimo (€).")
            return

        try:
            soglia = float(testo.strip().replace(",", "."))
        except ValueError:
            self._view.show_alert("Importo non valido: inserire un numero.")
            return

        if soglia < 0 or soglia != soglia or soglia == float("inf"):
            self._view.show_alert("Inserire un importo maggiore o uguale a 0.")
            return


        self._model.costruisci_grafo(soglia)


        lista = self._view.lista_visualizzazione
        lista.controls.clear()
        lista.controls.append(ft.Text(f"Numero di Filiali: {self._model.get_num_nodes()}"))
        lista.controls.append(ft.Text(f"Numero di Collegamenti: {self._model.get_num_edges()}"))
        for i, (u, v, attr) in enumerate(self._model.get_all_edges(), start=1):
            lista.controls.append(
                ft.Text(f"{i}) [{u} -> {v}] -- Importo medio per bonifico: € {attr['weight']:.2f}")
            )

        self._view.update()
