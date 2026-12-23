class Meta:
    def __init__(self, nome, indicador, valor, relacao):
        self.nome = nome
        self.indicador = indicador
        self.valor = valor
        self.relacao = relacao

    def get_nome(self):
        return self.nome

    def get_indicador(self):
        return self.indicador

    def get_valor(self):
        return self.valor

    def get_relacao(self):
        return self.relacao

    def set_nome(self, nome):
        self.nome = nome

    def set_indicador(self, indicador):
        self.indicador = indicador

    def set_valor(self, valor):
        self.valor = valor

    def set_relacao(self, relacao):
        self.relacao = relacao

    def __str__(self):
        return (
            f"Meta: {self.nome}"
            f"| Indicador: {self.indicador}"
            f"| Valor: {self.valor}"
            f"| Relação: {self.relacao}"
        )