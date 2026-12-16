
import sqlite3
from pathlib import Path

# Define o caminho do banco de dados
DATABASE = Path(__file__).resolve().parent.parent / "techflow.db"


def conectar():
    """Cria uma conexao com o banco de dados."""
    conexao = sqlite3.connect(DATABASE)
    conexao.row_factory = sqlite3.Row
    return conexao


def inicializar_banco():
    """Cria a tabela de tarefas caso ainda nao exista."""
    conexao = conectar()

    try:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS tarefas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                descricao TEXT,
                status TEXT NOT NULL DEFAULT 'A Fazer',
                data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conexao.commit()
    finally:
        conexao.close()


def criar_tarefa(titulo, descricao):
    """Cadastra uma nova tarefa no banco de dados."""
    if not titulo or not titulo.strip():
        raise ValueError("O titulo da tarefa e obrigatorio.")

    conexao = conectar()

    try:
        cursor = conexao.execute(
            "INSERT INTO tarefas (titulo, descricao) VALUES (?, ?)",
            (titulo.strip(), descricao)
        )
        conexao.commit()
        return cursor.lastrowid
    finally:
        conexao.close()


if __name__ == "__main__":
    inicializar_banco()
    print("Banco de dados criado com sucesso!")
