from pais import Pais

class GestorDados:
    def __init__(self):
        self.lista_paises = []
        self.total_internet = 0
        self.total_investigacao = 0
        self.total_industria = 0
        self.total_zero_internet = 0
        self.total_zero_investigacao = 0
        self.total_zero_industria = 0

    def carregar_internet(self):
        try:
            with open("internet.csv", "r") as f1:
                linhas = list(f1)
                for linha in linhas[1:]:
                    dados = linha.split(",")
                    nome = dados[0]
                    codigo = dados[1]
                    ano = int(dados[2])
                    valor = float(dados[3])
    
                    pais_encontrado = False
                    for pais in self.lista_paises:
                        if pais.get_codigo() == codigo:
                            pais_encontrado = True
                            break
                    if pais_encontrado == False:
                        novo_pais = Pais(nome, codigo)
                        self.lista_paises.append(novo_pais)
                        pais = novo_pais
                    if valor == 0:
                        self.total_zero_internet += 1
                        continue
                    pais.adicionar_internet(ano, valor)
                    self.total_internet += 1
        except FileNotFoundError:
            print("Não foi encontrado o ficheiro.")
                            
    def carregar_investigacao(self):
        try:
            with open("investigacao.csv", "r") as f2:
                linhas = list(f2)
                for linha in linhas[1:]:
                    dados = linha.split(",")
                    nome = dados[0]
                    codigo = dados[1]
                    ano = int(dados[2])
                    valor = float(dados[3])
    
                    pais_encontrado = False
                    for pais in self.lista_paises:
                        if pais.get_codigo() == codigo:
                            pais_encontrado = True
                            break
                    if pais_encontrado == False:
                        novo_pais = Pais(nome, codigo)
                        self.lista_paises.append(novo_pais)
                        pais = novo_pais
                    if valor == 0:
                        self.total_zero_investigacao += 1
                        continue
                    pais.adicionar_investigacao(ano, valor)
                    self.total_investigacao += 1
        except FileNotFoundError:
            print("Não foi encontrado o ficheiro.")
                            
    def carregar_industria(self):
        try:
            with open("industria.csv", "r") as f3:
                linhas = list(f3)
                for linha in linhas[1:]:
                    dados = linha.split(",")
                    nome = dados[0]
                    codigo = dados[1]
                    ano = int(dados[2])
                    valor = float(dados[3])
    
                    pais_encontrado = False
                    for pais in self.lista_paises:
                        if pais.get_codigo() == codigo:
                            pais_encontrado = True
                            break
                    if pais_encontrado == False:
                        novo_pais = Pais(nome, codigo)
                        self.lista_paises.append(novo_pais)
                        pais = novo_pais
                    if valor == 0:
                        self.total_zero_industria += 1
                        continue
                    pais.adicionar_industria(ano, valor)
                    self.total_industria += 1
        except FileNotFoundError:
            print("Não foi encontrado o ficheiro.")
                            
    def carregar_datasets(self):
        self.lista_paises.clear()
        self.total_internet = 0
        self.total_investigacao = 0
        self.total_industria = 0
        self.total_zero_internet = 0
        self.total_zero_investigacao = 0
        self.total_zero_industria = 0
        self.carregar_internet()
        self.carregar_investigacao()
        self.carregar_industria()
        if self.total_zero_internet > 0:
            print(f"! Internet.csv: {self.total_zero_internet} linha(s) com valor 0 (dados em falta) ignorada(s).")
        if self.total_zero_investigacao > 0:
            print(f"! Investigacao.csv: {self.total_zero_investigacao} linha(s) com valor 0 (dados em falta) ignorada(s).")
        if self.total_zero_industria > 0:
            print(f"! Industria.csv: {self.total_zero_industria} linha(s) com valor 0 (dados em falta) ignorada(s).")
        print()
        print("Internet:", self.total_internet, "registos lidos")
        print("I&D:", self.total_investigacao, "registos lidos")
        print("Indústria:", self.total_industria, "registos lidos")
        print("Total de países carregados:", len(self.lista_paises))

if __name__ == "__main__":
    gestor = GestorDados()
    gestor.carregar_datasets()