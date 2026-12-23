# Ficheiro principal: é este que se executa (python main.py).

from gestor import Gestor
from interface import mostrar_menu_inicial, ler_opcao, esperar_enter


class Main:
    """Controla o ciclo principal do programa."""

    def __init__(self):
        self.__gestor = Gestor()

    def executar(self):
        """Ciclo principal: mostra o menu inicial até o utilizador escolher Sair."""
        self.__gestor.carregar_dados()
        if len(self.__gestor.get_lista_textos()) == 0:
            print("\n  [!] Não existem textos na pasta \"textos\". O programa vai fechar.")
            return

        while True:
            textos = self.__gestor.get_lista_textos()
            proibidas = self.__gestor.get_lexico_palavras_proibidas().get_palavras_proibidas()
            mostrar_menu_inicial(len(textos), len(proibidas))
            escolha = ler_opcao(["0", "1", "2", "3", "4", "5", "6", "7"])

            if escolha == "1":
                self.__gestor.listar_textos()
            elif escolha == "2":
                self.__gestor.pesquisar_textos()
            elif escolha == "3":
                self.__gestor.processar_texto()
                continue
            elif escolha == "4":
                self.__gestor.listar_palavras_proibidas()
            elif escolha == "5":
                self.__gestor.adicionar_palavra_proibida()
            elif escolha == "6":
                self.__gestor.apagar_palavra_proibida()
            elif escolha == "7":
                self.__gestor.editar_palavras_proibidas()
            else:
                print("\nObrigado por usar o Gestor. Até à próxima!")
                break

            esperar_enter()


try:
    programa = Main()
    programa.executar()
except (KeyboardInterrupt, EOFError):
    # Ctrl+C ou fim do input: termina com uma mensagem em vez de mostrar um erro
    print("\n\nPrograma interrompido. Até à próxima!")
