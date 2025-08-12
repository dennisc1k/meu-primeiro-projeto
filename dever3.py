class Veiculo:
    def __init__(self, make: str, model: str):
        self.make = make
        self.model = model

class Carro(Veiculo):
    def __init__(self, make: str, model: str, portas: int):
        super().__init__(make, model)
        self.portas = portas

    def exibir_detalhes(self):
        print(f"Carro - Marca: {self.make}, Modelo: {self.model}, Portas: {self.portas}")

class Motocicleta(Veiculo):
    def __init__(self, make: str, model: str, deslocamento: float):
        super().__init__(make, model)
        self.deslocamento = deslocamento

    def exibir_detalhes(self):
        print(f"Motocicleta - Marca: {self.make}, Modelo: {self.model}, Deslocamento: {self.deslocamento}cc")

# Teste
carro = Carro("Toyota", "Corolla", 4)
moto = Motocicleta("Honda", "CB500", 500.0)

carro.exibir_detalhes()
moto.exibir_detalhes()