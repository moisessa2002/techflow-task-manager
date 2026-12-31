
import sqlite3
from pathlib import Path


BANCO = Path(__file__).resolve().parent.parent / "techflow.db"


def conectar():
    """Cria uma conexao com o banco de dados."""
    conexao = sqlite3.connect(BANCO)
    conexao.row_factory = sqlite3.Row
    return conexao


def inicializar_banco():
    """Cria a tabela de tarefas."""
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
    """Cadastra uma nova tarefa."""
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


def listar_tarefas():
    """Retorna todas as tarefas cadastradas."""
    conexao = conectar()

    try:
        tarefas = conexao.execute(
            "SELECT * FROM tarefas ORDER BY id DESC"
        ).fetchall()
        return tarefas
    finally:
        conexao.close()


def buscar_tarefa(id_tarefa):
    """Busca uma tarefa pelo ID."""
    conexao = conectar()

    try:
        return conexao.execute(
            "SELECT * FROM tarefas WHERE id = ?",
            (id_tarefa,)
        ).fetchone()
    finally:
        conexao.close()


def atualizar_tarefa(id_tarefa, titulo, descricao, status):
    """Atualiza os dados de uma tarefa."""
    if not titulo or not titulo.strip():
        raise ValueError("O titulo da tarefa e obrigatorio.")

    status_validos = ["A Fazer", "Em Progresso", "Concluido"]

    if status not in status_validos:
        raise ValueError("Status invalido.")

    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            UPDATE tarefas
            SET titulo = ?, descricao = ?, status = ?
            WHERE id = ?
            """,
            (titulo.strip(), descricao, status, id_tarefa)
        )
        conexao.commit()
        return cursor.rowcount > 0
    finally:
        conexao.close()


def excluir_tarefa(id_tarefa):
    """Exclui uma tarefa pelo ID."""
    conexao = conectar()

    try:
        cursor = conexao.execute(
            "DELETE FROM tarefas WHERE id = ?",
            (id_tarefa,)
        )
        conexao.commit()
        return cursor.rowcount > 0
    finally:
        conexao.close()


if __name__ == "__main__":
    inicializar_banco()
    print("Banco de dados criado com sucesso!")
