from dataclasses import dataclass


@dataclass
class Collegamento:
    id_filiale_1: int
    id_filiale_2: int
    importo_totale: float
    num_bonifici: int

    @property
    def valore(self):
        return self.importo_totale / self.num_bonifici
