from conexao import conectar


def relatorio_produtos_produtores():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT *
    FROM vw_produtos_produtores
    """)

    resultados = cursor.fetchall()

    print("\n========== RELATÓRIO DE PRODUTOS ==========")

    if len(resultados) == 0:
        print("Nenhum produto encontrado.")
    else:
        for linha in resultados:
            print("\n-------------------------------------------")
            print(f"Produto: {linha[0]}")
            print(f"Categoria: {linha[1]}")
            print(f"Preço: R$ {linha[2]}")
            print(f"Estoque disponível: {linha[3]}")
            print(f"Produtor: {linha[4]}")
            print(f"CPF do produtor: {linha[5]}")
            print(f"Cidade: {linha[6]}")

    cursor.close()
    conexao.close()


def relatorio_vendas_feiras():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT *
    FROM vw_vendas_feiras
    """)

    resultados = cursor.fetchall()

    print("\n========== RELATÓRIO DE VENDAS POR FEIRA ==========")

    if len(resultados) == 0:
        print("Nenhuma venda encontrada.")
    else:
        for linha in resultados:
            print("\n-------------------------------------------")
            print(f"Data da venda: {linha[0]}")
            print(f"Forma de pagamento: {linha[1]}")
            print(f"Valor total: R$ {linha[2]}")
            print(f"Feira: {linha[3]}")
            print(f"Local: {linha[4]}")
            print(f"Data da feira: {linha[5]}")

    cursor.close()
    conexao.close()


def relatorio_itens_venda():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT *
    FROM vw_itens_venda
    """)

    resultados = cursor.fetchall()

    print("\n========== RELATÓRIO DE ITENS VENDIDOS ==========")

    if len(resultados) == 0:
        print("Nenhum item vendido encontrado.")
    else:
        for linha in resultados:
            print("\n-------------------------------------------")
            print(f"Produto: {linha[0]}")
            print(f"Produtor: {linha[1]}")
            print(f"CPF do produtor: {linha[2]}")
            print(f"Quantidade vendida: {linha[3]}")
            print(f"Valor unitário: R$ {linha[4]}")
            print(f"Subtotal: R$ {linha[5]}")
            print(f"Data da venda: {linha[6]}")

    cursor.close()
    conexao.close()


def relatorio_faturamento():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT *
    FROM vw_faturamento
    """)

    resultados = cursor.fetchall()

    print("\n========== RELATÓRIO DE FATURAMENTO ==========")

    if len(resultados) == 0:
        print("Nenhum faturamento encontrado.")
    else:
        for data, total_vendas, total_faturado in resultados:
            print("\n-------------------------------------------")
            print(f"Data: {data}")
            print(f"Total de vendas: {total_vendas}")
            print(f"Valor faturado: R$ {total_faturado}")

    cursor.close()
    conexao.close()