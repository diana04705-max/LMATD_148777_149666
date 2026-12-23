from pais import Pais
from meta import Meta
from gestorDados import GestorDados

class Gestor:
    def __init__(self):
        self.gestor_dados = GestorDados()
        self.lista_paises = self.gestor_dados.lista_paises
        self.lista_metas = []

    def carregar_datasets(self):
        self.gestor_dados.carregar_datasets()
    
    def listar_paises(self):
        for i in range(len(self.lista_paises)):
            print(f"{i + 1}. {self.lista_paises[i]}")

    def consultar_indicadores(self):
        pesquisa = input("Introduza o nome ou código: ").upper()
        if pesquisa == "":
            return
        pais_encontrado = False
        for pais in self.lista_paises:
            if pais.get_codigo() == pesquisa or pais.get_nome().upper() == pesquisa:
                pais_encontrado = True
                break
        if pais_encontrado == False:
            print("País não encontrado.")
            return
        
        try:
            ano = int(input("Introduza o ano: "))
        except ValueError:
            print("Deve introduzir um ano válido.")
            return

        if ano in pais.get_internet():
            internet = f"{pais.get_internet()[ano]:.2f}"
        else:
            internet = "sem dados"

        if ano in pais.get_investigacao():
            investigacao = f"{pais.get_investigacao()[ano]:.2f}"
        else:
            investigacao = "sem dados"

        if ano in pais.get_industria():
            industria = f"{pais.get_industria()[ano]:.2f}"
        else:
            industria = "sem dados"
        print()
        print(str(pais) + " - " + str(ano))
        print("-----------------------------------------------------------------")
        print(f"{'Internet:':<15}{internet:>12}  % da população")
        print(f"{'I&D:':<15}{investigacao:>12}  % do PIB")
        print(f"{'Indústria:':<15}{industria:>12}  % do PIB")
        print()
        print("Anos com dados de Internet:", list(pais.get_internet().keys()))
        print("Anos com dados de I&D:", list(pais.get_investigacao().keys()))
        print("Anos com dados de Indústria:", list(pais.get_industria().keys()))

    def comparar_paises(self):
        pais1 = input("Introduza o 1º país (nome ou código): ").upper()
        pais2 = input("Introduza o 2º país (nome ou código): ").upper()
        if pais1 == "" or pais2 == "":
            return
        pais1_encontrado = False
        pais2_encontrado = False
        for pais in self.lista_paises:
            if pais.get_codigo() == pais1 or pais.get_nome().upper() == pais1:
                pais1_encontrado = True
                pais1_dados = pais
            if pais.get_codigo() == pais2 or pais.get_nome().upper() == pais2:
                pais2_encontrado = True
                pais2_dados = pais
                
        if pais1_encontrado == False or pais2_encontrado == False:
            print("Não é possível relacionar os dois países.")
            return
        try:
            ano = int(input("Introduza o ano: "))
        except ValueError:
            print("Deve introduzir um ano válido.")
            return
        
        if ano in pais1_dados.get_internet():
            internet1 = f"{pais1_dados.get_internet()[ano]:.2f}"
        else:
            internet1 = "sem dados"
        if ano in pais2_dados.get_internet():
            internet2 = f"{pais2_dados.get_internet()[ano]:.2f}"
        else:
            internet2 = "sem dados"

        if ano in pais1_dados.get_investigacao():
            investigacao1 = f"{pais1_dados.get_investigacao()[ano]:.2f}"
        else:
            investigacao1 = "sem dados"
        if ano in pais2_dados.get_investigacao():
            investigacao2 = f"{pais2_dados.get_investigacao()[ano]:.2f}"
        else:
            investigacao2 = "sem dados"

        if ano in pais1_dados.get_industria():
            industria1 = f"{pais1_dados.get_industria()[ano]:.2f}"
        else:
            industria1 = "sem dados"
        if ano in pais2_dados.get_industria():
            industria2 = f"{pais2_dados.get_industria()[ano]:.2f}"
        else:
            industria2 = "sem dados"
        print()
        print(str(pais1_dados) + " e " + str(pais2_dados) + " - " + str(ano))
        print("-----------------------------------------------------------------")
        print(f"{'Internet:':<15}{internet1:>12}{internet2:>12}  % da população")
        print(f"{'I&D:':<15}{investigacao1:>12}{investigacao2:>12}  % do PIB")
        print(f"{'Indústria:':<15}{industria1:>12}{industria2:>12}  % do PIB")

    def criar_meta(self):
        nome = input("Nome da meta: ").capitalize()
        if nome == "":
            print("Deve introduzir um nome para a meta.")
            return
        for meta in self.lista_metas:
            if meta.get_nome() == nome:
                print("Já existe uma meta com esse nome.")
                return
        Indicadores = ["Internet", "Investigação", "Indústria"]
        print(Indicadores)
        indicador = input("Indicador: ").capitalize()
        if indicador not in Indicadores:
            print("Indicador inválido.")
            return
        try:
            valor = float(input("Introduza o valor pretendido: "))
            if valor < 0 or valor > 100:
                raise ValueError
        except ValueError:
            print("Deve introduzir um valor numérico entre 0 e 100.")
            return
        relacoes = ["<", ">", "==", "<=", ">="]
        relacao = input("Relação: ")
        if relacao not in relacoes:
            print("Relação inválida.")
            return
        nova_meta = Meta(nome, indicador, valor, relacao)
        self.lista_metas.append(nova_meta)
        print("Meta criada com sucesso.")

    def listar_metas(self):
        if len(self.lista_metas) == 0:
            print("Ainda não existem metas criadas.")
            return
        for i in range(len(self.lista_metas)):
            print(f"{i + 1}. {self.lista_metas[i].get_nome()}")
            print(f"     Indicador: {self.lista_metas[i].get_indicador()}")
            print(f"     Valor: {self.lista_metas[i].get_valor()}")
            print(f"     Relação: {self.lista_metas[i].get_relacao()}")
            if i < len(self.lista_metas) - 1:
                print()

    def editar_meta(self):
        if len(self.lista_metas) == 0:
            print("Ainda não existem metas criadas.")
            return
        for i in range(len(self.lista_metas)):
            print(f"{i + 1}. {self.lista_metas[i].get_nome()}")
        nome = input("Nome da meta que pretende editar: ").capitalize()
        meta_encontrada = False
        for meta in self.lista_metas:
            if meta.get_nome() == nome:
                meta_encontrada = True
                break
        if meta_encontrada == False:
            print("Meta não encontrada.")
            return
        print("-----------------------------------------------------------------")
        while True:
            print("Meta selecionada:", meta.get_nome())
            print("O que pretende editar?")
            print("1. Nome")
            print("2. Indicador")
            print("3. Valor")
            print("4. Relação")
            print("0. Guardar alterações")

            opcao = input("Escolha uma opção: ")
            print()
            if opcao == "0":
                print("Alterações guardadas com sucesso.")
                break
            elif opcao == "1":
                novo_nome = input("Novo nome da meta: ").capitalize()
                if novo_nome == "":
                    print("O nome não pode ficar vazio.")
                else:
                    for outra_meta in self.lista_metas:
                        if outra_meta != meta and outra_meta.get_nome() == novo_nome:
                            print("Já existe uma meta com esse nome.")
                            break
                    else:
                        meta.set_nome(novo_nome)
                        print("Nome alterado com sucesso.")
            elif opcao == "2":
                Indicadores = ["Internet", "Investigação", "Indústria"]
                print(Indicadores)
                novo_indicador = input("Novo indicador: ").capitalize()
                if novo_indicador not in Indicadores:
                    print("Indicador inválido.")
                else:
                    meta.set_indicador(novo_indicador)
                    print("Indicador alterado com sucesso.")
            elif opcao == "3":
                try:
                    novo_valor = float(input("Introduza o valor pretendido: "))
                    if novo_valor < 0 or novo_valor > 100:
                        raise ValueError
                    else:
                        meta.set_valor(novo_valor)
                        print("Valor alterado com sucesso.")
                except ValueError:
                    print("Deve introduzir um valor numérico entre 0 e 100.")
            elif opcao == "4":
                relacoes = ["<", ">", "==", "<=", ">="]
                nova_relacao = input("Relação: ")
                if nova_relacao not in relacoes:
                    print("Relação inválida.")
                else:
                    meta.set_relacao(nova_relacao)
                    print("Relação alterada com sucesso.")
            else:
                print("Opção inválida.")
            print()

    def apagar_meta(self):
        if len(self.lista_metas) == 0:
            print("Ainda não existem metas criadas.")
            return
        nome = input("Nome da meta que pretende apagar: ").capitalize()
        meta_encontrada = False
        for meta in self.lista_metas:
            if meta.get_nome() == nome:
                meta_encontrada = True
                resposta = input("Tem a certeza que pretende apagar esta meta? ").capitalize()
                if resposta == "Sim" or resposta == "S":
                    self.lista_metas.remove(meta)
                    print("Meta apagada com sucesso.")
                else:
                    print("Operação cancelada.")
                break
        if meta_encontrada == False:
            print("Meta não encontrada.")

    def visualizar_paises_cumprem_meta(self):
        if len(self.lista_metas) == 0:
            print("Ainda não existem metas criadas.")
            return
        for i in range(len(self.lista_metas)):
            print(f"{i + 1}. {self.lista_metas[i].get_nome()}")

        nome = input("Nome da meta: ").capitalize()
        meta_encontrada = False
        for meta in self.lista_metas:
            if meta.get_nome() == nome:
                meta_encontrada = True
                break
        if meta_encontrada == False:
            print("Meta não encontrada.")
            return
        while True:
            print("Meta selecionada:", meta.get_nome())
            print("O que pretende consultar?")
            print("1. Países que cumprem a meta num determinado ano")
            print("2. Anos em que um país cumpriu a meta")
            print("0. Voltar ao menu principal")

            opcao = input("Escolha uma opção: ")
            print()
            if opcao == "0":
                break
            elif opcao == "1":
                try:
                    ano = int(input("Introduza o ano que pretende consultar: "))
                except ValueError:
                    print("Deve introduzir um ano válido.")
                    return
                paises_encontrados = 0
                for pais in self.lista_paises:
                    if meta.get_indicador() == "Internet":
                        dados = pais.get_internet()
                    elif meta.get_indicador() == "Investigação":
                        dados = pais.get_investigacao()
                    else:
                        dados = pais.get_industria()
                    if ano in dados:
                        valor_real = dados[ano]
                        if meta.get_relacao() == "<":
                            cumpre = valor_real < meta.get_valor()
                        elif meta.get_relacao() == ">":
                            cumpre = valor_real > meta.get_valor()
                        elif meta.get_relacao() == "==":
                            cumpre = valor_real == meta.get_valor()
                        elif meta.get_relacao() == "<=":
                            cumpre = valor_real <= meta.get_valor()
                        elif meta.get_relacao() == ">=":
                            cumpre = valor_real >= meta.get_valor()
                        if cumpre:
                            print(f"{pais.get_nome()}: {valor_real}%")
                            paises_encontrados += 1
                if paises_encontrados == 0:
                    print("Nenhum país cumpre a meta ou não existem dados para esse ano.")
            elif opcao == "2":
                pesquisa = input("Introduza o nome ou código: ").upper()
                if pesquisa == "":
                    print("Deve introduzir um país.")
                    continue
                pais_encontrado = False
                for pais in self.lista_paises:
                    if pais.get_codigo() == pesquisa or pais.get_nome().upper() == pesquisa:
                        pais_encontrado = True
                        break
                if pais_encontrado == False:
                    print("País não encontrado.")
                    return
                if meta.get_indicador() == "Internet":
                    dados = pais.get_internet()
                elif meta.get_indicador() == "Investigação":
                    dados = pais.get_investigacao()
                else:
                    dados = pais.get_industria()
                anos_encontrados = 0
                for ano in dados:
                    valor_real = dados[ano]
                    if meta.get_relacao() == "<":
                        cumpre = valor_real < meta.get_valor()
                    elif meta.get_relacao() == ">":
                        cumpre = valor_real > meta.get_valor()
                    elif meta.get_relacao() == "==":
                        cumpre = valor_real == meta.get_valor()
                    elif meta.get_relacao() == "<=":
                        cumpre = valor_real <= meta.get_valor()
                    elif meta.get_relacao() == ">=":
                        cumpre = valor_real >= meta.get_valor()
                    if cumpre:
                        print(f"Ano {ano}: {valor_real}%")
                        anos_encontrados += 1
                print()
                if anos_encontrados == 0:
                    print("Este país não cumpriu a meta em nenhum ano.")