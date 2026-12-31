
import sqlite3
from pathlib import Path


BANCO = Path(__file__).resolve().parent.parent / "techflow.db"

PRIORIDADES = ["Baixa", "Média", "Alta"]


def conectar():
    """Cria uma conexao com o banco de dados."""
    conexao = sqlite3.connect(BANCO)
    conexao.row_factory = sqlite3.Row
    return conexao


def inicializar_banco():
    """Cria e atualiza a tabela de tarefas."""
    conexao = conectar()

    try:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS tarefas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                descricao TEXT,
                status TEXT NOT NULL DEFAULT 'A Fazer',
                prioridade TEXT NOT NULL DEFAULT 'Média',
                data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        colunas = conexao.execute(
            "PRAGMA table_info(tarefas)"
        ).fetchall()

        nomes = [coluna["name"] for coluna in colunas]

        if "prioridade" not in nomes:
            conexao.execute("""
                ALTER TABLE tarefas
                ADD COLUMN prioridade TEXT NOT NULL DEFAULT 'Média'
            """)

        conexao.commit()
    finally:
        conexao.close()


def criar_tarefa(titulo, descricao, prioridade="Média"):
    """Cadastra uma nova tarefa."""
    if not titulo or not titulo.strip():
        raise ValueError("O titulo da tarefa e obrigatorio.")

    if prioridade not in PRIORIDADES:
        raise ValueError("Prioridade invalida.")

    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            INSERT INTO tarefas (titulo, descricao, prioridade)
            VALUES (?, ?, ?)
            """,
            (titulo.strip(), descricao, prioridade)
        )

        conexao.commit()
        return cursor.lastrowid
    finally:
        conexao.close()


def listar_tarefas():
    """Retorna as tarefas organizadas por prioridade."""
    conexao = conectar()

    try:
        tarefas = conexao.execute("""
            SELECT * FROM tarefas
            ORDER BY
                CASE prioridade
                    WHEN 'Alta' THEN 1
                    WHEN 'Média' THEN 2
                    WHEN 'Baixa' THEN 3
                    ELSE 4
                END,
                id DESC
        """).fetchall()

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


def atualizar_tarefa(
    id_tarefa, titulo, descricao, status, prioridade="Média"
):
    """Atualiza os dados de uma tarefa."""
    if not titulo or not titulo.strip():
        raise ValueError("O titulo da tarefa e obrigatorio.")

    status_validos = ["A Fazer", "Em Progresso", "Concluido"]

    if status not in status_validos:
        raise ValueError("Status invalido.")

    if prioridade not in PRIORIDADES:
        raise ValueError("Prioridade invalida.")

    conexao = conectar()

    try:
        cursor = conexao.execute(
            """
            UPDATE tarefas
            SET titulo = ?, descricao = ?, status = ?, prioridade = ?
            WHERE id = ?
            """,
            (titulo.strip(), descricao, status, prioridade, id_tarefa)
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
    print("Banco de dados atualizado com sucesso!")
