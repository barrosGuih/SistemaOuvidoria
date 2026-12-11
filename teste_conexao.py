
from conexao import conectar

banco = conectar()

if banco:
    print("Conectado ao TiDB Cloud!")

    cursor = banco.cursor()
    cursor.execute("SELECT DATABASE()")

    print("Banco conectado:", cursor.fetchone()[0])

    cursor.close()
    banco.close()
else:
    print("Não foi possível conectar.")
