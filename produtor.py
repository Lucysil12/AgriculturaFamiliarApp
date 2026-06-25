from conexao import conectar


def cadastrar_produtor(nome, cpf, telefone, cidade):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        cursor.callproc(
            "sp_cadastrar_produtor",
            [nome, cpf, telefone, cidade]
        )

        conexao.commit()

        print("Produtor cadastrado com sucesso!")

    except Exception as erro:

        print("Erro ao cadastrar produtor:", erro)

    cursor.close()
    conexao.close()


def listar_produtores():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT *
    FROM Produtor
    """)

    produtores = cursor.fetchall()

    if len(produtores) == 0:

        print("Nenhum produtor encontrado.")

    else:

        for produtor in produtores:

            print("\n----------------------------")
            print(f"Nome: {produtor[1]}")
            print(f"CPF: {produtor[2]}")
            print(f"Telefone: {produtor[3]}")
            print(f"Cidade: {produtor[4]}")

    cursor.close()
    conexao.close()


def atualizar_produtor(cpf, telefone, cidade):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        cursor.execute("""
        UPDATE Produtor
        SET telefone = %s,
            cidade = %s
        WHERE cpf = %s
        """, (telefone, cidade, cpf))

        conexao.commit()

        print("Produtor atualizado com sucesso!")

    except Exception as erro:

        print("Erro ao atualizar produtor:", erro)

    cursor.close()
    conexao.close()


def excluir_produtor(cpf):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        cursor.execute("""
        DELETE FROM Produtor
        WHERE cpf = %s
        """, (cpf,))

        conexao.commit()

        print("Produtor excluído com sucesso!")

    except Exception as erro:

        print("Erro ao excluir produtor:", erro)

    cursor.close()
    conexao.close()