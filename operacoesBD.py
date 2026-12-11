
# OperacoesBD.py

from conexao import conectar


class OperacoesBD:

    # LISTAR TODAS AS MANIFESTAÇÕES
    def listar(self):
        conexao = conectar()

        if conexao is None:
            return []

        cursor = None

        try:
            cursor = conexao.cursor(dictionary=True)

            cursor.execute(
                "SELECT * FROM manifestacoes ORDER BY id"
            )

            resultados = cursor.fetchall()

            return resultados

        except Exception as erro:
            print("Erro ao listar manifestações:", erro)
            return []

        finally:
            if cursor:
                cursor.close()

            conexao.close()

    # PESQUISAR MANIFESTAÇÃO PELO CÓDIGO
    def pesquisar_indice(self, codigo):
        conexao = conectar()

        if conexao is None:
            return []

        cursor = None

        try:
            cursor = conexao.cursor(dictionary=True)

            cursor.execute(
                "SELECT * FROM manifestacoes WHERE id = %s",
                (codigo,)
            )

            resultados = cursor.fetchall()

            return resultados

        except Exception as erro:
            print("Erro ao pesquisar manifestação:", erro)
            return []

        finally:
            if cursor:
                cursor.close()

            conexao.close()

    # PESQUISAR MANIFESTAÇÃO PELO NOME
    def pesquisar_nome(self, nome):
        conexao = conectar()

        if conexao is None:
            return []

        cursor = None

        try:
            cursor = conexao.cursor(dictionary=True)

            cursor.execute(
                "SELECT * FROM manifestacoes WHERE nome LIKE %s",
                ("%" + nome + "%",)
            )

            resultados = cursor.fetchall()

            return resultados

        except Exception as erro:
            print("Erro ao pesquisar nome:", erro)
            return []

        finally:
            if cursor:
                cursor.close()

            conexao.close()

    # ADICIONAR MANIFESTAÇÃO
    def adicionar(self, nome, tipo, descricao):
        conexao = conectar()

        if conexao is None:
            return False

        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute(
                """
                INSERT INTO manifestacoes (nome, tipo, descricao)
                VALUES (%s, %s, %s)
                """,
                (nome, tipo, descricao)
            )

            conexao.commit()

            return True

        except Exception as erro:
            conexao.rollback()
            print("Erro ao cadastrar manifestação:", erro)
            return False

        finally:
            if cursor:
                cursor.close()

            conexao.close()

    # ALTERAR MANIFESTAÇÃO
    def alterar(self, codigo, nome, tipo, descricao):
        conexao = conectar()

        if conexao is None:
            return False

        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute(
                """
                UPDATE manifestacoes
                SET nome = %s,
                    tipo = %s,
                    descricao = %s
                WHERE id = %s
                """,
                (nome, tipo, descricao, codigo)
            )

            alterou = cursor.rowcount > 0

            conexao.commit()

            return alterou

        except Exception as erro:
            conexao.rollback()
            print("Erro ao alterar manifestação:", erro)
            return False

        finally:
            if cursor:
                cursor.close()

            conexao.close()

    # EXCLUIR MANIFESTAÇÃO
    def excluir(self, codigo):
        conexao = conectar()

        if conexao is None:
            return False

        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute(
                "DELETE FROM manifestacoes WHERE id = %s",
                (codigo,)
            )

            excluiu = cursor.rowcount > 0

            conexao.commit()

            return excluiu

        except Exception as erro:
            conexao.rollback()
            print("Erro ao excluir manifestação:", erro)
            return False

        finally:
            if cursor:
                cursor.close()

            conexao.close()

    # CONTAR QUANTIDADE DE MANIFESTAÇÕES
    def quantidade(self):
        conexao = conectar()

        if conexao is None:
            return 0

        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute(
                "SELECT COUNT(*) FROM manifestacoes"
            )

            resultado = cursor.fetchone()[0]

            return resultado

        except Exception as erro:
            print("Erro ao contar manifestações:", erro)
            return 0

        finally:
            if cursor:
                cursor.close()

            conexao.close()
