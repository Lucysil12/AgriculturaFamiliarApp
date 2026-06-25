from produtor import *
from produto import *
from feira import *
from venda import *
from relatorio import *


def menu_produtores():

    while True:

        print("\n===== PRODUTORES =====")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Atualizar")
        print("4 - Excluir")
        print("0 - Voltar")

        op = input("Escolha: ")

        if op == "1":

            nome = input("Nome: ")
            cpf = input("CPF: ")
            telefone = input("Telefone: ")
            cidade = input("Cidade: ")

            cadastrar_produtor(nome, cpf, telefone, cidade)

        elif op == "2":

            listar_produtores()

        elif op == "3":

            cpf = input("CPF: ")
            telefone = input("Novo telefone: ")
            cidade = input("Nova cidade: ")

            atualizar_produtor(cpf, telefone, cidade)

        elif op == "4":

            cpf = input("CPF: ")

            excluir_produtor(cpf)

        elif op == "0":

            break


def menu_produtos():

    while True:

        print("\n===== PRODUTOS =====")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Atualizar")
        print("4 - Excluir")
        print("0 - Voltar")

        op = input("Escolha: ")

        if op == "1":

            nome = input("Nome: ")
            categoria = input("Categoria: ")
            preco = float(input("Preço: "))
            quantidade = int(input("Quantidade em estoque: "))
            cpf = input("CPF do produtor: ")

            cadastrar_produto(
                nome,
                categoria,
                preco,
                quantidade,
                cpf
            )

        elif op == "2":

            listar_produtos()

        elif op == "3":

            nome = input("Nome do produto: ")
            cpf = input("CPF do produtor: ")
            preco = float(input("Novo preço: "))
            quantidade = int(input("Nova quantidade: "))

            atualizar_produto(
                nome,
                cpf,
                preco,
                quantidade
            )

        elif op == "4":

            nome = input("Nome do produto: ")
            cpf = input("CPF do produtor: ")

            excluir_produto(
                nome,
                cpf
            )

        elif op == "0":

            break


def menu_feiras():

    while True:

        print("\n===== FEIRAS =====")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Atualizar")
        print("4 - Excluir")
        print("0 - Voltar")

        op = input("Escolha: ")

        if op == "1":

            nome = input("Nome da feira: ")
            local = input("Local: ")
            data = input("Data (AAAA-MM-DD): ")

            cadastrar_feira(
                nome,
                local,
                data
            )

        elif op == "2":

            listar_feiras()

        elif op == "3":

            nome = input("Nome da feira: ")
            data = input("Data (AAAA-MM-DD): ")
            local = input("Novo local: ")

            atualizar_feira(
                nome,
                data,
                local
            )

        elif op == "4":

            nome = input("Nome da feira: ")
            data = input("Data (AAAA-MM-DD): ")

            excluir_feira(
                nome,
                data
            )

        elif op == "0":

            break


def menu_vendas():

    while True:

        print("1 - Abrir Nova Venda")
        print("2 - Adicionar Produto à Venda")
        print("3 - Listar Vendas")
        print("4 - Listar Produtos Vendidos")
        print("0 - Voltar")

        op = input("Escolha: ")

        if op == "1":

            feira = input("Nome da feira: ")
            data = input("Data da feira (AAAA-MM-DD): ")
            forma = input("Forma pagamento (Pix/Dinheiro/Cartão): ")

            registrar_venda(
                feira,
                data,
                forma
            )

        elif op == "2":

            feira = input("Nome da feira: ")
            data = input("Data da feira (AAAA-MM-DD): ")
            produto = input("Nome do produto: ")
            cpf = input("CPF do produtor: ")
            quantidade = int(input("Quantidade: "))

            adicionar_item_venda(
                feira,
                data,
                produto,
                cpf,
                quantidade
            )

        elif op == "3":

            listar_vendas()

        elif op == "4":

            listar_itens_venda()

        elif op == "0":

            break


def menu_relatorios():

    while True:

        print("\n===== RELATÓRIOS =====")
        print("1 - Produtos e Produtores")
        print("2 - Vendas por Feira")
        print("3 - Itens Vendidos")
        print("4 - Faturamento")
        print("0 - Voltar")

        op = input("Escolha: ")

        if op == "1":

            relatorio_produtos_produtores()

        elif op == "2":

            relatorio_vendas_feiras()

        elif op == "3":

            relatorio_itens_venda()

        elif op == "4":

            relatorio_faturamento()

        elif op == "0":

            break


while True:

    print("\n===================================")
    print(" SISTEMA AGRICULTURA FAMILIAR")
    print("===================================")
    print("1 - Produtores")
    print("2 - Produtos")
    print("3 - Feiras")
    print("4 - Vendas")
    print("5 - Relatórios")
    print("0 - Sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":

        menu_produtores()

    elif opcao == "2":

        menu_produtos()

    elif opcao == "3":

        menu_feiras()

    elif opcao == "4":

        menu_vendas()

    elif opcao == "5":

        menu_relatorios()

    elif opcao == "0":

        print("Sistema encerrado.")
        break

    else:

        print("Opção inválida!")