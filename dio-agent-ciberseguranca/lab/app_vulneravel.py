"""
Login de exemplo VULNERÁVEL a SQL Injection.

APENAS PARA LABORATÓRIO LOCAL — NÃO USAR EM PRODUÇÃO.

Este arquivo existe só para estudo: mostra como a montagem de uma consulta
SQL por junção de texto permite que a entrada do usuário altere o comando.
A versão corrigida está em lab/app_corrigido.py.

Uso:
    python3 lab/app_vulneravel.py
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

    FALHA: os valores digitados são colados direto no texto da consulta.
    Assim, o banco não consegue separar o que é dado do que é comando.
    """
    consulta = (
        "SELECT id, usuario FROM usuarios "
        "WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    )
    return conexao.execute(consulta).fetchone()


if __name__ == "__main__":
    banco = criar_banco()
    print("Login de laboratório (versão vulnerável)")
    nome = input("Usuário: ")
    chave = input("Senha: ")
    resultado = autenticar(banco, nome, chave)
    print("Login aceito." if resultado else "Usuário ou senha inválidos.")
