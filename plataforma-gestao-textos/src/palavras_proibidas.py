# Classe que gere o léxico de palavras proibidas.

from ficheiros import ler_ficheiro, escrever_ficheiro
from texto import separar_palavras


class PalavrasProibidas:
    """Guarda a lista de palavras proibidas e procura-as nos textos."""

    def __init__(self, caminho):
        self.__caminho = caminho
        self.__palavras_proibidas = []

    def get_palavras_proibidas(self):
        return self.__palavras_proibidas

    def set_palavras_proibidas(self, palavras):
        """Grava a lista nova no ficheiro e só depois a guarda em memória."""
        # Se a escrita der erro (OSError), a linha de baixo não corre e a lista fica como estava
        escrever_ficheiro(self.__caminho, "\n".join(palavras) + "\n")
        self.__palavras_proibidas = palavras

    def carregar(self):
        """Lê o léxico do ficheiro: cada linha é uma palavra."""
        self.__palavras_proibidas = []
        for linha in ler_ficheiro(self.__caminho).split("\n"):
            palavra = linha.strip().lower()
            # Ignora linhas vazias e palavras repetidas
            if palavra != "" and palavra not in self.__palavras_proibidas:
                self.__palavras_proibidas.append(palavra)

    def adicionar_palavra(self, palavra):
        """Adiciona a palavra e atualiza o ficheiro. Devolve False se ela já existir."""
        if palavra in self.__palavras_proibidas:
            return False
        self.set_palavras_proibidas(self.__palavras_proibidas + [palavra])
        return True

    def remover_palavra(self, palavra):
        """Remove a palavra e atualiza o ficheiro. Devolve False se ela não existir."""
        if palavra not in self.__palavras_proibidas:
            return False
        restantes = []
        for proibida in self.__palavras_proibidas:
            if proibida != palavra:
                restantes.append(proibida)
        self.set_palavras_proibidas(restantes)
        return True

    def editar_palavra(self, antiga, nova):
        """Troca a palavra antiga pela nova, na mesma posição, e atualiza o ficheiro."""
        alteradas = []
        for proibida in self.__palavras_proibidas:
            if proibida == antiga:
                alteradas.append(nova)
            else:
                alteradas.append(proibida)
        self.set_palavras_proibidas(alteradas)

    def analisar_texto(self, texto):
        """Devolve uma lista de [palavra proibida, nº de ocorrências] das que aparecem no título e no corpo."""
        palavras = separar_palavras(texto.get_titulo() + " " + texto.get_corpo())
        encontradas = []
        for proibida in self.__palavras_proibidas:
            ocorrencias = palavras.count(proibida)
            if ocorrencias > 0:
                encontradas.append([proibida, ocorrencias])
        return encontradas

    def listar_palavras_proibidas(self, texto):
        """Mostra no ecrã as palavras proibidas que aparecem no texto."""
        encontradas = self.analisar_texto(texto)
        if len(encontradas) == 0:
            print("\n[✔] Nenhuma palavra proibida neste texto.")
        else:
            print("\nPalavras proibidas encontradas:")
            for par in encontradas:
                print("  -", par[0], "(" + str(par[1]) + "x)")
