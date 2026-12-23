# Classe Texto e a função que separa um texto em palavras.


class Texto:
    """Representa um texto lido de um ficheiro."""

    def __init__(self, id_texto, nome_ficheiro, titulo, corpo):
        # Os dois underscores tornam os atributos privados: fora da classe usam-se os getters
        self.__id = id_texto
        self.__nome_ficheiro = nome_ficheiro
        self.__titulo = titulo
        self.set_corpo(corpo)

    def __str__(self):
        """Devolve a linha no formato pedido: <ID> | <Nome do ficheiro> | <Título>."""
        return str(self.__id) + " | " + self.__nome_ficheiro + " | " + self.__titulo

    # Getters: devolvem o valor de cada atributo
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

    # Setters: só o título e o corpo podem mudar (o ID e o ficheiro identificam o texto)
    def set_titulo(self, titulo):
        self.__titulo = titulo

    def set_corpo(self, corpo):
        """Muda o corpo e atualiza logo o tamanho, para nunca ficarem diferentes."""
        self.__corpo = corpo
        self.__tamanho = len(corpo)


def separar_palavras(conteudo):
    """Devolve a lista de palavras do texto, em minúsculas e sem pontuação."""
    conteudo = conteudo.lower()
    for simbolo in set(conteudo):  # set: cada carácter diferente do texto, uma só vez
        # isalnum é False para tudo o que não é letra nem número: pontuação, #, @, emojis...
        # O "_" fica, porque pode fazer parte de uma palavra do léxico (palavra_1)
        if not simbolo.isalnum() and simbolo != "_":
            conteudo = conteudo.replace(simbolo, " ")
    return conteudo.split()
