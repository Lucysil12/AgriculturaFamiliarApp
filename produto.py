from conexao import conectar


def cadastrar_produto(nome, categoria, preco, quantidade_estoque, cpf_produtor):

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.callproc(
            "sp_cadastrar_produto",
            [nome, categoria, preco, quantidade_estoque, cpf_produtor]
        )

        conexao.commit()
        print("Produto cadastrado com sucesso!")

    except Exception as erro:
        print("Erro ao cadastrar produto:", erro)

    cursor.close()
    conexao.close()


def listar_produtos():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT *
    FROM vw_produtos_produtores
    """)

    produtos = cursor.fetchall()

    if len(produtos) == 0:
        print("Nenhum produto encontrado.")

    else:
        for produto in produtos:

            print("\n----------------------------")
            print(f"Produto: {produto[0]}")
            print(f"Categoria: {produto[1]}")
            print(f"Preço: R$ {produto[2]}")
            print(f"Estoque: {produto[3]}")
            print(f"Produtor: {produto[4]}")
            print(f"CPF: {produto[5]}")
            print(f"Cidade: {produto[6]}")

    cursor.close()
    conexao.close()

def atualizar_produto(nome, cpf_produtor, preco, quantidade_estoque):

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
        UPDATE Produto p
        JOIN Produtor pr ON p.id_produtor = pr.id_produtor
        SET p.preco = %s,
            p.quantidade_estoque = %s
        WHERE p.nome = %s
        AND pr.cpf = %s
        """, (preco, quantidade_estoque, nome, cpf_produtor))

        conexao.commit()
        print("Produto atualizado com sucesso!")

    except Exception as erro:
        print("Erro ao atualizar produto:", erro)

    cursor.close()
    conexao.close()


def excluir_produto(nome, cpf_produtor):

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
        DELETE p FROM Produto p
        JOIN Produtor pr ON p.id_produtor = pr.id_produtor
        WHERE p.nome = %s
        AND pr.cpf = %s
        """, (nome, cpf_produtor))

        conexao.commit()
        print("Produto excluído com sucesso!")

    except Exception as erro:
        print("Erro ao excluir produto:", erro)

    cursor.close()
    conexao.close()