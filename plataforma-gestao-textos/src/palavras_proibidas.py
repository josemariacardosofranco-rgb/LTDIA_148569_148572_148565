from texto import separar_palavras


class PalavrasProibidas:

    def __init__(self, caminho):
        self.__caminho = caminho
        self.__palavras_proibidas = []

    def get_palavras_proibidas(self):
        return self.__palavras_proibidas

    def set_palavras_proibidas(self, palavras):
        self.__palavras_proibidas = palavras

    def carregar(self):
        with open(self.__caminho, "r", encoding="utf-8-sig") as ficheiro:
            for linha in ficheiro:
                palavra = linha.strip().lower()
                if palavra != "" and palavra not in self.__palavras_proibidas:
                    self.__palavras_proibidas.append(palavra)

    def guardar(self):
        with open(self.__caminho, "w", encoding="utf-8") as ficheiro:
            for palavra in self.__palavras_proibidas:
                ficheiro.write(palavra + "\n")

    def adicionar_palavra(self, palavra):
        if palavra in self.__palavras_proibidas:
            return False
        self.__palavras_proibidas.append(palavra)
        self.guardar()
        return True

    def remover_palavra(self, palavra):
        if palavra not in self.__palavras_proibidas:
            return False
        self.__palavras_proibidas.remove(palavra)
        self.guardar()
        return True

    def editar_palavra(self, antiga, nova):
        posicao = self.__palavras_proibidas.index(antiga)
        self.__palavras_proibidas[posicao] = nova
        self.guardar()

    def analisar_texto(self, texto):
        palavras = separar_palavras(texto.get_titulo() + " " + texto.get_corpo())
        encontradas = []
        for proibida in self.__palavras_proibidas:
            ocorrencias = palavras.count(proibida)
            if ocorrencias > 0:
                encontradas.append([proibida, ocorrencias])
        return encontradas

    def listar_palavras_proibidas(self, texto):
        encontradas = self.analisar_texto(texto)
        if len(encontradas) == 0:
            print("\n[✔] Nenhuma palavra proibida neste texto.")
        else:
            print("\nPalavras proibidas encontradas:")
            for par in encontradas:
                print("  -", par[0], "(" + str(par[1]) + "x)")
