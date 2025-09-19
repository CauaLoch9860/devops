# servico.py
import sqlite3

def conectar_banco():
    """
    Cria uma conexão com um banco SQLite em memória.
    Retorna (conn, cursor)
    """
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT)')
    return conn, cursor

def cadastrar_usuario(nome):
    """
    Cadastra um usuário e retorna a tupla (id, nome).
    """
    if not nome or not isinstance(nome, str):
        raise ValueError("Nome inválido")
    
    conn, cursor = conectar_banco()
    cursor.execute('INSERT INTO usuarios (nome) VALUES (?)', (nome,))
    conn.commit()
    cursor.execute('SELECT * FROM usuarios WHERE nome = ?', (nome,))
    return cursor.fetchone()
