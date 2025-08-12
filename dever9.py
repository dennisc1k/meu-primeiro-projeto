class Produto:
    def __init__(self, quantidade: int, preco: float):
        self.__quantidade = quantidade if quantidade >= 0 else 0
        self.__preco = preco if preco >= 0 else 0.0

    def alterar_quantidade(self, nova_quantidade: int):
        if nova_quantidade >= 0:
            self.__quantidade = nova_quantidade
            print(f"Quantidade alterada para {self.__quantidade}")
        else:
            print("Quantidade inválida. Deve ser maior ou igual a zero.")

    def alterar_preco(self, novo_preco: float):
        if novo_preco >= 0:
            self.__preco = novo_preco
            print(f"Preço alterado para {self.__preco:.2f}")
        else:
            print("Preço inválido. Deve ser maior ou igual a zero.")

    def consultar_quantidade(self):
        return self.__quantidade

    def consultar_preco(self):
        return self.__preco

# Teste
produto = Produto(10, 25.5)
print(f"Quantidade inicial: {produto.consultar_quantidade()}")
print(f"Preço inicial: {produto.consultar_preco():.2f}")

produto.alterar_quantidade(20)
produto.alterar_preco(30.0)
produto.alterar_quantidade(-5)  # Teste de validação
produto.alterar_preco(-10.0)    # Teste de validação

print(f"Quantidade final: {produto.consultar_quantidade()}")
print(f"Preço final: {produto.consultar_preco():.2f}")