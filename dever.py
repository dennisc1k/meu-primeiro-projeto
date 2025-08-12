# Classe base
class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def fazer_som(self):
        print(f"{self.name} faz: {self.sound}")

# Subclasse Cachorro
class Cachorro(Animal):
    def __init__(self, name):
        super().__init__(name, "Au Au")

    def fazer_som(self):
        print(f"{self.name} diz: Au Au")

# Subclasse Gato
class Gato(Animal):
    def __init__(self, name):
        super().__init__(name, "Miau")

    def fazer_som(self):
        print(f"{self.name} diz: Miau")

# Teste
cachorro = Cachorro("Rex")
gato = Gato("Mimi")

cachorro.fazer_som()  # Saída esperada: Rex diz: Bark
gato.fazer_som()      # Saída esperada: Mimi diz: Meow
