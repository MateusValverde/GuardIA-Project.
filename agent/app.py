import sqlite3
 
def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    query = "SELECT * FROM usuarios WHERE usuario= ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    resultado = cursor.fetchone()
    conexao.close()

if resultado:
        return "Acesso concedido"
else:
    return "Acesso negado"

    