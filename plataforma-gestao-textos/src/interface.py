LARGURA = 50


def desenhar_cabecalho(subtitulo=""):
    print()
    print("╔" + "═" * (LARGURA - 2) + "╗")
    print("║" + "GESTOR DE CONTEÚDOS TEXTUAIS".center(LARGURA - 2) + "║")
    if subtitulo != "":
        print("║" + subtitulo.center(LARGURA - 2) + "║")
    print("╚" + "═" * (LARGURA - 2) + "╝")


def mostrar_menu_inicial(numero_textos, numero_proibidas):
    desenhar_cabecalho()
    print(" 1) Listar textos")
    print(" 2) Pesquisar textos por palavra-chave")
    print(" 3) Processar texto")
    print(" 4) Listar palavras proibidas")
    print(" 5) Adicionar palavra proibida")
    print(" 6) Apagar palavra proibida")
    print(" 7) Editar palavra proibida")
    print(" 0) Sair")
    print("\n ── Textos: " + str(numero_textos) + "  |  Palavras proibidas: " + str(numero_proibidas) + " ──")


def mostrar_menu_processamento(texto):
    desenhar_cabecalho("Processamento de texto")
    print(" Texto:")
    print(" " + str(texto))
    print()
    print(" 1) Visualizar corpo")
    print(" 2) Ver tamanho do corpo")
    print(" 3) Listar palavras proibidas no texto")
    print(" 4) Realizar análise de sentimento")
    print(" 5) Criar relatório completo")
    print(" 6) Voltar ao menu inicial")


def ler_opcao(opcoes_validas):
    while True:
        escolha = input("\nEscolha uma opção: ").strip()
        if escolha in opcoes_validas:
            return escolha
        print("  [!] Opção inválida. Tente uma destas:", ", ".join(opcoes_validas))


def ler_id():
    while True:
        try:
            return int(input("\nIndique o ID do texto: "))
        except ValueError:
            print("  [!] O ID tem de ser um número inteiro.")


def ler_palavra(mensagem):
    while True:
        palavra = input(mensagem).strip().lower()
        if palavra == "":
            print("  [!] Não escreveu nada.")
        elif " " in palavra:
            print("  [!] Escreva apenas uma palavra (sem espaços).")
        else:
            return palavra


def esperar_enter():
    input("\n(prima ENTER para continuar)")
