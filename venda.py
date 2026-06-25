from conexao import conectar


def registrar_venda(nome_feira, data_feira, forma_pagamento):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        cursor.callproc(
            "sp_registrar_venda",
            [nome_feira, data_feira, forma_pagamento]
        )

        conexao.commit()

        print("\n========================================")
        print("      VENDA ABERTA COM SUCESSO!")
        print("========================================")
        print(f"Feira: {nome_feira}")
        print(f"Data da feira: {data_feira}")
        print(f"Forma de pagamento: {forma_pagamento}")
        print("Valor da venda: R$ 0,00")
        print("\nAgora adicione os produtos à venda.")

    except Exception as erro:

        print("Erro ao registrar venda:", erro)

    cursor.close()
    conexao.close()


def adicionar_item_venda(nome_feira, data_feira, nome_produto, cpf_produtor, quantidade):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        cursor.callproc(
            "sp_adicionar_item_venda",
            [
                nome_feira,
                data_feira,
                nome_produto,
                cpf_produtor,
                quantidade
            ]
        )

        conexao.commit()

        print("\n========================================")
        print("    PRODUTO ADICIONADO À VENDA!")
        print("========================================")
        print(f"Produto: {nome_produto}")
        print(f"CPF do produtor: {cpf_produtor}")
        print(f"Quantidade: {quantidade}")
        print("\nO valor da venda foi atualizado automaticamente.")

    except Exception as erro:

         mensagem = str(erro)

         if "Estoque insuficiente" in mensagem:

             print("\n========================================")
             print("          VENDA NÃO REALIZADA")
             print("========================================")
             print("Motivo: Estoque insuficiente.")
             print("Verifique a quantidade disponível do produto.")

         elif "Produto não encontrado" in mensagem:

              print("\nProduto não encontrado.")

         elif "Venda não encontrada" in mensagem:

              print("\nVenda não encontrada.")

         else:

             print("\nErro:", mensagem)

    cursor.close()
    conexao.close()


def listar_vendas():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT *
    FROM vw_vendas_feiras
    """)

    vendas = cursor.fetchall()

    if len(vendas) == 0:

        print("Nenhuma venda encontrada.")

    else:

        for venda in vendas:

            print("\n----------------------------")
            print(f"Data da venda: {venda[0]}")
            print(f"Forma de pagamento: {venda[1]}")
            print(f"Valor total: R$ {venda[2]}")
            print(f"Feira: {venda[3]}")
            print(f"Local: {venda[4]}")
            print(f"Data da feira: {venda[5]}")

    cursor.close()
    conexao.close()

def listar_itens_venda():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT *
    FROM vw_itens_venda
    """)

    itens = cursor.fetchall()

    if len(itens) == 0:

        print("Nenhum item encontrado.")

    else:

        for item in itens:

            print("\n----------------------------")
            print(f"Produto: {item[0]}")
            print(f"Produtor: {item[1]}")
            print(f"CPF: {item[2]}")
            print(f"Quantidade: {item[3]}")
            print(f"Valor unitário: R$ {item[4]}")
            print(f"Subtotal: R$ {item[5]}")
            print(f"Data da venda: {item[6]}")

    cursor.close()
    conexao.close()