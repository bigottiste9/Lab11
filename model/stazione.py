class Stazione:
    def __init__(self, id, nome, localita, altitudine, binari, attiva):
        self.id = id
        self.nome = nome
        self.localita = localita
        self.altitudine = altitudine
        self.binari = binari
        self.attiva = attiva

    def __str__(self):
        return self.nome