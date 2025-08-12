class Roupas:
    def __init__(self, size: str, color: str):
        self.size = size
        self.color = color

class Camisa(Roupas):
    def __init__(self, size: str, color: str, sleeve_length: str):
        super().__init__(size, color)
        self.sleeve_length = sleeve_length

    def display_details(self):
        print(f"Camisa - Tamanho: {self.size}, Cor: {self.color}, Comprimento da Manga: {self.sleeve_length}")

class Calca(Roupas):
    def __init__(self, size: str, color: str, waist_size: int):
        super().__init__(size, color)
        self.waist_size = waist_size

    def display_details(self):
        print(f"Calça - Tamanho: {self.size}, Cor: {self.color}, Cintura: {self.waist_size}")

# Teste
camisa = Camisa("M", "Azul", "Longa")
calca = Calca("G", "Preta", 32)
camisa.display_details()
calca.display_details()