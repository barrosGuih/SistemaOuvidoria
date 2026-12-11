
from operacoesBD import OperacoesBD

# GRUPO FORMADO POR:
# GUILHERME BARROS CUNHA
# EMANUEL SILVA CAVALCANTE DE VASCONCELOS JUNIOR
# MILLENE DA SILVA MACHADO


bd = OperacoesBD()


def exibir_manifestacoes(manifestacoes):

    if not manifestacoes:
        print("\nNenhuma manifestação encontrada.")
        return

    for manifestacao in manifestacoes:
        print("\n--------------------------------")
        print("Código:", manifestacao["id"])
        print("Nome:", manifestacao["nome"])
        print("Tipo:", manifestacao["tipo"])
        print("Descrição:", manifestacao["descricao"])
        print("--------------------------------")


def listar_manifestacoes():

    print("\n================================")
    print("      LISTA DE MANIFESTAÇÕES")
    print("================================")

    manifestacoes = bd.listar()
    exibir_manifestacoes(manifestacoes)


def pesquisar_manifestacao():

    print("\n================================")
    print("      PESQUISAR MANIFESTAÇÃO")
    print("================================")

    print("\n1 - Pesquisar por nome")
    print("2 - Pesquisar por índice/código")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":

        nome = input("Digite o nome do cidadão: ").strip()

        if nome == "":
            print("\nDigite um nome válido.")
            return

        manifestacoes = bd.pesquisar_nome(nome)
        exibir_manifestacoes(manifestacoes)

    elif opcao == "2":

        try:
            codigo = int(input("Digite o código da manifestação: "))
            manifestacoes = bd.pesquisar_indice(codigo)
            exibir_manifestacoes(manifestacoes)

        except ValueError:
            print("\nDigite apenas números.")

    else:
        print("\nOpção inválida!")


def cadastrar_manifestacao():

    print("\n================================")
    print("      CADASTRAR MANIFESTAÇÃO")
    print("================================")

    nome = input("Nome do cidadão: ").strip()

    if nome == "":
        print("\nO nome é obrigatório!")
        return

    print("\nEscolha o tipo da manifestação:")
    print("1 - Reclamação")
    print("2 - Sugestão")
    print("3 - Elogio")
    print("4 - Denúncia")

    opcao_tipo = input("Digite a opção: ")

    tipos = {
        "1": "Reclamação",
        "2": "Sugestão",
        "3": "Elogio",
        "4": "Denúncia"
    }

    if opcao_tipo not in tipos:
        print("\nOpção inválida!")
        return

    tipo = tipos[opcao_tipo]

    descricao = input("Digite a manifestação: ").strip()

    if descricao == "":
        print("\nA manifestação é obrigatória!")
        return

    resultado = bd.adicionar(nome, tipo, descricao)

    if resultado:
        print("\nManifestação cadastrada com sucesso!")
    else:
        print("\nNão foi possível cadastrar a manifestação.")


def alterar_manifestacao():

    print("\n================================")
    print("      ALTERAR MANIFESTAÇÃO")
    print("================================")

    try:
        codigo = int(input("Digite o código da manifestação: "))

        manifestacoes = bd.pesquisar_indice(codigo)

        if not manifestacoes:
            print("\nManifestação não encontrada.")
            return

        print("\nManifestação atual:")
        exibir_manifestacoes(manifestacoes)

        novo_nome = input("Novo nome: ").strip()

        if novo_nome == "":
            print("\nO nome é obrigatório!")
            return

        print("\nNovo tipo:")
        print("1 - Reclamação")
        print("2 - Sugestão")
        print("3 - Elogio")
        print("4 - Denúncia")

        tipos = {
            "1": "Reclamação",
            "2": "Sugestão",
            "3": "Elogio",
            "4": "Denúncia"
        }

        opcao_tipo = input("Digite a opção: ")

        if opcao_tipo not in tipos:
            print("\nTipo inválido!")
            return

        novo_tipo = tipos[opcao_tipo]

        nova_descricao = input("Nova manifestação: ").strip()

        if nova_descricao == "":
            print("\nA manifestação é obrigatória!")
            return

        resultado = bd.alterar(
            codigo,
            novo_nome,
            novo_tipo,
            nova_descricao
        )

        if resultado:
            print("\nManifestação alterada com sucesso!")
        else:
            print("\nNão foi possível alterar.")

    except ValueError:
        print("\nDigite apenas números para o código.")


def excluir_manifestacao():

    print("\n================================")
    print("      EXCLUIR MANIFESTAÇÃO")
    print("================================")

    try:
        codigo = int(input("Digite o código da manifestação: "))

        manifestacoes = bd.pesquisar_indice(codigo)

        if not manifestacoes:
            print("\nManifestação não encontrada.")
            return

        print("\nManifestação selecionada:")
        exibir_manifestacoes(manifestacoes)

        confirmacao = input(
            "\nDeseja realmente excluir? (S/N): "
        ).strip()

        if confirmacao.upper() == "S":

            resultado = bd.excluir(codigo)

            if resultado:
                print("\nManifestação excluída com sucesso!")
            else:
                print("\nNão foi possível excluir.")

        else:
            print("\nExclusão cancelada.")

    except ValueError:
        print("\nDigite apenas números.")


def quantidade_manifestacoes():

    print("\n================================")
    print("   QUANTIDADE DE MANIFESTAÇÕES")
    print("================================")

    total = bd.quantidade()

    print("\nTotal de manifestações cadastradas:", total)


# MENU PRINCIPAL

while True:

    print("\n==========================================")
    print("          SISTEMA DE OUVIDORIA")
    print("==========================================")
    print("1 - Listar manifestações")
    print("2 - Pesquisar manifestação")
    print("3 - Adicionar manifestação")
    print("4 - Alterar manifestação")
    print("5 - Excluir manifestação")
    print("6 - Quantidade de manifestações")
    print("7 - Sair")
    print("==========================================")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        listar_manifestacoes()

    elif opcao == "2":
        pesquisar_manifestacao()

    elif opcao == "3":
        cadastrar_manifestacao()

    elif opcao == "4":
        alterar_manifestacao()

    elif opcao == "5":
        excluir_manifestacao()

    elif opcao == "6":
        quantidade_manifestacoes()

    elif opcao == "7":
        print("\nSistema encerrado.")
        print("Obrigado por utilizar a Ouvidoria!")
        break

    else:
        print("\nOpção inválida! Digite uma opção de 1 a 7.")
