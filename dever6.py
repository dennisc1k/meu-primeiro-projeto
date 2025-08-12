class Pessoa:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

class Professor(Pessoa):
    def __init__(self, name: str, age: int, assunto: str):
        super().__init__(name, age)
        self.assunto = assunto

    def teach(self):
        print(f"{self.name} está ensinando {self.assunto}.")

class Aluno(Pessoa):
    def __init__(self, name: str, age: int, nota: int):
        super().__init__(name, age)
        self.nota = nota

    def study(self):
        print(f"{self.name} está estudando. Nota atual: {self.nota}")

# Teste
professor = Professor("Maria", 40, "Matemática")
aluno = Aluno("João", 16, 9)

professor.teach()
aluno.study()