# OperacoesBD.py

import mysql.connector
from conexao import conectar


class OperacoesBD:

    def listar(self):
        conexao = conectar()

        if conexao is None:
            return []

        cursor = conexao.cursor(dictionary=True)

        cursor.execute("SELECT * FROM manifestacoes ORDER BY id")

        resultados = cursor.fetchall()

        cursor.close()
        conexao.close()

        return resultados

    def pesquisar_indice(self, codigo):
        conexao = conectar()

        if conexao is None:
            return []

        cursor = conexao.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM manifestacoes WHERE id = %s",
            (codigo,)
        )

        resultados = cursor.fetchall()

        cursor.close()
        conexao.close()

        return resultados

    def pesquisar_nome(self, nome):
        conexao = conectar()

        if conexao is None:
            return []

        cursor = conexao.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM manifestacoes WHERE nome LIKE %s",
            ("%" + nome + "%",)
        )

        resultados = cursor.fetchall()

        cursor.close()
        conexao.close()

        return resultados

    def adicionar(self, nome, tipo, descricao):
        conexao = conectar()

        if conexao is None:
            return False

        cursor = conexao.cursor()

        cursor.execute(
            """
            INSERT INTO manifestacoes (nome, tipo, descricao)
            VALUES (%s, %s, %s)
            """,
            (nome, tipo, descricao)
        )

        conexao.commit()

        cursor.close()
        conexao.close()

        return True

    def alterar(self, codigo, nome, tipo, descricao):
        conexao = conectar()

        if conexao is None:
            return False

        cursor = conexao.cursor()

        cursor.execute(
            """
            UPDATE manifestacoes
            SET nome = %s, tipo = %s, descricao = %s
            WHERE id = %s
            """,
            (nome, tipo, descricao, codigo)
        )

        alterou = cursor.rowcount > 0

        conexao.commit()

        cursor.close()
        conexao.close()

        return alterou

    def excluir(self, codigo):
        conexao = conectar()

        if conexao is None:
            return False

        cursor = conexao.cursor()

        cursor.execute(
            "DELETE FROM manifestacoes WHERE id = %s",
            (codigo,)
        )

        excluiu = cursor.rowcount > 0

        conexao.commit()

        cursor.close()
        conexao.close()

        return excluiu

    def quantidade(self):
        conexao = conectar()

        if conexao is None:
            return 0

        cursor = conexao.cursor()

        cursor.execute("SELECT COUNT(*) FROM manifestacoes")

        resultado = cursor.fetchone()[0]

        cursor.close()
        conexao.close()

        return resultado