class Conta:
    def __init__(self, holder: str, balance: float = 0.0):
        self.__holder = holder
        self.__balance = balance

    def deposit(self, amount: float):
        if amount > 0:
            self.__balance += amount
            print(f"Depósito de {amount:.2f} realizado. Saldo atual: {self.__balance:.2f}")
        else:
            print("Valor de depósito inválido.")

    def withdraw(self, amount: float):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"Saque de {amount:.2f} realizado. Saldo atual: {self.__balance:.2f}")
        else:
            print("Saldo insuficiente ou valor inválido.")

    def ver_saldo(self):
        return self.__balance

# Teste
conta = Conta("João", 100.0)
print(f"Saldo inicial: {conta.ver_saldo():.2f}")
conta.deposit(50)
conta.withdraw(30)
conta.withdraw(150)
print(f"Saldo final: {conta.ver_saldo():.2f}")