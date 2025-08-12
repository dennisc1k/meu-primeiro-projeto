
class Produto:
    def __init__(self, name: str, price: float, em_estoque: int):
        self.name = name
        self.price = price
        self.__em_estoque = em_estoque

    def verificar_estoque(self):
        return self.__em_estoque

    def vender(self):
        if self.__em_estoque > 0:
            self.__em_estoque -= 1
            print(f"{self.name} vendido! Estoque restante: {self.__em_estoque}")
        else:
            print(f"{self.name} está fora de estoque!")

    def aplicar_desconto(self, percentual: float):
        self.price -= self.price * (percentual / 100)
        print(f"Novo preço de {self.name}: {self.price:.2f}")

class Eletronico(Produto):
    def __init__(self, name: str, price: float, em_estoque: int, marca: str, garantia_meses: int):
        super().__init__(name, price, em_estoque)
        self.marca = marca
        self.garantia_meses = garantia_meses

class Comida(Produto):
    def __init__(self, name: str, price: float, em_estoque: int, validade: str, vegetariano: bool):
        super().__init__(name, price, em_estoque)
        self.validade = validade
        self.vegetariano = vegetariano

# Teste
eletronico = Eletronico("Notebook", 3500.0, 5, "Dell", 24)
comida = Comida("Bolo", 25.0, 10, "2025-12-31", True)

print(f"Estoque de {eletronico.name}: {eletronico.verificar_estoque()}")
eletronico.vender()
eletronico.aplicar_desconto(10)

print(f"Estoque de {comida.name}: {comida.verificar_estoque()}")
comida.vender()  
comida.aplicar_desconto(20)    