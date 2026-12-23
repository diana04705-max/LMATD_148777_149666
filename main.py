from gestor import Gestor

class Main:
    def __init__(self):
        self.gestor = Gestor()
        self.menu_principal()

    def menu_principal(self):
        while True:
            print("=================================================================")
            print("Plataforma de Monitorização da Transformação Digital e Industrial")
            print("=================================================================")
            print(" 1. Carregar datasets")
            print(" 2. Listar países")
            print(" 3. Consultar indicadores de um país / ano")
            print(" 4. Comparar indicadores entre países")
            print(" 5. Criar meta de transformação digital")
            print(" 6. Listar metas")
            print(" 7. Editar meta")
            print(" 8. Apagar meta")
            print(" 9. Visualizar países que cumprem uma meta selecionada")
            print(" 0. Sair")
            try:
                opcao = int(input("Escolha uma opção: "))
                if opcao < 0 or opcao > 9:
                    print("Deve introduzir um número inteiro entre 0 e 9.")
                else:
                    print()
                    print("=================================================================")
                    if opcao == 0:
                        print("Sair...")
                        break
                    elif opcao == 1:
                        print("Carregar datasets")
                        print("-----------------------------------------------------------------")
                        self.gestor.carregar_datasets()
                    elif opcao == 2:
                        print("Listar países")
                        print("-----------------------------------------------------------------")
                        self.gestor.listar_paises()
                    elif opcao == 3:
                        print("Consultar indicadores")
                        print("-----------------------------------------------------------------")
                        self.gestor.consultar_indicadores()
                    elif opcao == 4:
                        print("Comparar países")
                        print("-----------------------------------------------------------------")
                        self.gestor.comparar_paises()
                    elif opcao == 5:
                        print("Criar meta")
                        print("-----------------------------------------------------------------")
                        self.gestor.criar_meta()
                    elif opcao == 6:
                        print("Listar metas")
                        print("-----------------------------------------------------------------")
                        self.gestor.listar_metas()
                    elif opcao == 7:
                        print("Editar meta")
                        print("-----------------------------------------------------------------")
                        self.gestor.editar_meta()
                    elif opcao == 8:
                        print("Apagar meta")
                        print("-----------------------------------------------------------------")
                        self.gestor.apagar_meta()
                    elif opcao == 9:
                        print("Visualizar países que cumprem meta")
                        print("-----------------------------------------------------------------")
                        self.gestor.visualizar_paises_cumprem_meta()
                        
                    print()
            except ValueError:
                print("Erro: Deve introduzir um número inteiro.")

if __name__ == "__main__":
    Main()