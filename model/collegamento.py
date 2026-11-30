from dataclasses import dataclass

@dataclass
class Collegamento:
    filiale_a : int
    filiale_b : int
    somma_importi : int
    num_bonifici : int

    def __str__(self):
        return f"{self.filiale_a} - {self.filiale_b} - {self.somma_importi} - {self.num_bonifici}"