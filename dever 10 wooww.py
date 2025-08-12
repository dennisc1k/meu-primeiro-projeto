class Usuario:
    def __init__(self, name: str, password: str):
        self.__name = name
        self.__password = password

    def authenticate(self, input_password: str):
        if input_password == self.__password:
            print("Autenticação bem-sucedida.")
            return True
        else:
            print("Senha incorreta.")
            return False

    def change_password(self, new_password: str):
        if len(new_password) >= 4:
            self.__password = new_password
            print("Senha alterada com sucesso.")
        else:
            print("A nova senha deve ter pelo menos 4 caracteres.")

# Teste
usuario = Usuario("dennis", "1234")
usuario.authenticate("1234")      # Deve autenticar
usuario.authenticate("4321")      # Deve falhar
usuario.change_password("abc")    # Deve falhar (muito curta)
usuario.change_password("nova123")
usuario.authenticate("nova123")   # Deve autenticar