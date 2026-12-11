
# conexao.py

import mysql.connector
from mysql.connector import Error


def conectar():

    try:
        conexao = mysql.connector.connect(
            host="gateway01.sa-east-1.prod.aws.tidbcloud.com",
            port=4000,
            user="2SQAU3uGh7YKig6.root",
            password="Qwv4MBQjflySCO2P",
            database="ouvidoria",

            # Segurança da conexão TiDB Cloud
            ssl_ca=r"C:\Users\Guih\Videos\certs\isrgrootx1.pem",
            ssl_verify_cert=True,
            ssl_verify_identity=True
        )

        return conexao

    except Error as erro:
        print("Erro ao conectar ao TiDB:", erro)
        return None
