# conexao.py

import mysql.connector
from mysql.connector import Error


def conectar():

    try:
        conexao = mysql.connector.connect(
            host="localhost",
            user="root",
            password="SUA_SENHA",
            database="ouvidoria"
        )

        return conexao

    except Error as erro:
        print("Erro ao conectar ao MySQL:", erro)
        return None