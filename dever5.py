
class Transporte:
    def __init__(self, tipo: str, velocity: float):
        self.tipo = tipo
        self.velocity = velocity

class Bicicleta(Transporte):
    def __init__(self, velocity: float, gear_count: int):
        super().__init__("Bicicleta", velocity)
        self.gear_count = gear_count

    def display_info(self):
        print(f"Tipo: {self.tipo}, Velocidade: {self.velocity} km/h, Marchas: {self.gear_count}")

class Carro(Transporte):
    def __init__(self, velocity: float, fuel_type: str):
        super().__init__("Carro", velocity)
        self.fuel_type = fuel_type

    def display_info(self):
        print(f"Tipo: {self.tipo}, Velocidade: {self.velocity} km/h, Combustível: {self.fuel_type}")

# Teste
bike = Bicicleta(25.0, 21)
car = Carro(180.0, "Gasolina")
bike.display_info() 
car.display_info()