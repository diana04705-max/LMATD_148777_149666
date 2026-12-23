class Pais:
    def __init__(self, nome, codigo):
        self.nome = nome
        self.codigo = codigo
        self.internet = {}
        self.investigacao = {}
        self.industria = {}

    def get_nome(self):
        return self.nome

    def get_codigo(self):
        return self.codigo

    def get_internet(self):
        return self.internet

    def get_investigacao(self):
        return self.investigacao

    def get_industria(self):
        return self.industria

    def adicionar_internet(self, ano, valor):
        self.internet[ano] = valor

    def adicionar_investigacao(self, ano, valor):
        self.investigacao[ano] = valor

    def adicionar_industria(self, ano, valor):
        self.industria[ano] = valor

    def __str__(self):
        return self.nome + "("+ self.codigo + ")"