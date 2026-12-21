"""
Login de exemplo CORRIGIDO contra SQL Injection.

Usa consultas parametrizadas: o comando SQL e os dados do usuário são
enviados separadamente ao banco, então a entrada nunca vira comando.

Uso:
    python3 lab/app_corrigido.py
"""

import sqlite3


def criar_banco():
    """Cria um banco SQLite em memória com dois usuários de teste."""
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)"
    )
    conexao.executemany(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        [("ana", "senha-da-ana"), ("bruno", "senha-do-bruno")],
    )
    conexao.commit()
    return conexao


def autenticar(conexao, usuario, senha):
    """Retorna a linha do usuário se o login for aceito, ou None.

    CORREÇÃO: os '?' são placeholders. O sqlite3 envia 'usuario' e 'senha'
    como dados, mesmo que contenham aspas ou palavras de SQL.
    """
    consulta = "SELECT id, usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    return conexao.execute(consulta, (usuario, senha)).fetchone()


if __name__ == "__main__":
    banco = criar_banco()
    print("Login de laboratório (versão corrigida)")
    nome = input("Usuário: ")
    chave = input("Senha: ")
    resultado = autenticar(banco, nome, chave)
    print("Login aceito." if resultado else "Usuário ou senha inválidos.")
