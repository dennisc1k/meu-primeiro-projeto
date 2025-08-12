class Funcionario:
    def __init__(self, nome: str, salario: float):
        self.nome = nome
        self.salario = salario

class Gerente(Funcionario):
    def calcular_bonus(self):
        return self.salario * 0.20

class Desenvolvedor(Funcionario):
    def calcular_bonus(self):
        return self.salario * 0.10

# Teste
gerente = Gerente("Ana", 8000.0)
desenvolvedor = Desenvolvedor("Carlos", 5000.0)

print(f"Gerente: {gerente.nome}, Bônus: {gerente.calcular_bonus()}")
print(f"Desenvolvedor: {desenvolvedor.nome}, Bônus: {desenvolvedor.calcular_bonus()}")