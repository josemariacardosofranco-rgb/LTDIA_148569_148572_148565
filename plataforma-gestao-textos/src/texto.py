class Texto:

    def __init__(self, id_texto, nome_ficheiro, titulo, corpo):
        self.__id = id_texto
        self.__nome_ficheiro = nome_ficheiro
        self.__titulo = titulo
        self.set_corpo(corpo)

    def __str__(self):
        return str(self.__id) + " | " + self.__nome_ficheiro + " | " + self.__titulo

    def get_id(self):
        return self.__id

    def get_nome_ficheiro(self):
        return self.__nome_ficheiro

    def get_titulo(self):
        return self.__titulo

    def get_corpo(self):
        return self.__corpo

    def get_tamanho(self):
        return self.__tamanho

    def set_titulo(self, titulo):
        self.__titulo = titulo

    def set_corpo(self, corpo):
        self.__corpo = corpo
        self.__tamanho = len(corpo)


def separar_palavras(conteudo):
    conteudo = conteudo.lower()
    for simbolo in set(conteudo):
        if not simbolo.isalnum() and simbolo != "_":
            conteudo = conteudo.replace(simbolo, " ")
    return conteudo.split()
