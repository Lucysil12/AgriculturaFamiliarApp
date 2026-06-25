from conexao import conectar


def cadastrar_feira(nome, local_feira, data_feira):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        cursor.callproc(
            "sp_cadastrar_feira",
            [nome, local_feira, data_feira]
        )

        conexao.commit()

        print("Feira cadastrada com sucesso!")

    except Exception as erro:

        print("Erro ao cadastrar feira:", erro)

    cursor.close()
    conexao.close()


def listar_feiras():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT *
    FROM Feira
    """)

    feiras = cursor.fetchall()

    if len(feiras) == 0:

        print("Nenhuma feira encontrada.")

    else:

        for feira in feiras:

            print("\n----------------------------")
            print(f"Nome: {feira[1]}")
            print(f"Local: {feira[2]}")
            print(f"Data: {feira[3]}")

    cursor.close()
    conexao.close()

def atualizar_feira(nome, data_feira, novo_local):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        cursor.execute("""
        UPDATE Feira
        SET local_feira = %s
        WHERE nome = %s
        AND data_feira = %s
        """, (novo_local, nome, data_feira))

        conexao.commit()

        print("Feira atualizada com sucesso!")

    except Exception as erro:

        print("Erro ao atualizar feira:", erro)

    cursor.close()
    conexao.close()


def excluir_feira(nome, data_feira):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        cursor.execute("""
        DELETE FROM Feira
        WHERE nome = %s
        AND data_feira = %s
        """, (nome, data_feira))

        conexao.commit()

        print("Feira excluída com sucesso!")

    except Exception as erro:

        print("Erro ao excluir feira:", erro)

    cursor.close()
    conexao.close()