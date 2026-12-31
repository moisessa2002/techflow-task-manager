
import sqlite3

import pytest

from src import models
from src.app import app


@pytest.fixture(autouse=True)
def banco_temporario(tmp_path, monkeypatch):
    banco = tmp_path / "teste.db"

    def conectar_teste():
        conexao = sqlite3.connect(banco)
        conexao.row_factory = sqlite3.Row
        return conexao

    monkeypatch.setattr(models, "conectar", conectar_teste)
    models.inicializar_banco()


def test_criar_tarefa():
    id_tarefa = models.criar_tarefa(
        "Verificar estoque",
        "Conferir produtos disponíveis"
    )

    assert id_tarefa > 0


def test_listar_tarefas():
    models.criar_tarefa("Organizar entregas", "Conferir pedidos")

    tarefas = models.listar_tarefas()

    assert len(tarefas) == 1
    assert tarefas[0]["titulo"] == "Organizar entregas"


def test_buscar_tarefa():
    id_tarefa = models.criar_tarefa("Teste", "Descrição")

    tarefa = models.buscar_tarefa(id_tarefa)

    assert tarefa is not None
    assert tarefa["titulo"] == "Teste"


def test_atualizar_tarefa():
    id_tarefa = models.criar_tarefa("Teste", "Descrição")

    models.atualizar_tarefa(
        id_tarefa,
        "Tarefa atualizada",
        "Nova descrição",
        "Em Progresso"
    )

    tarefa = models.buscar_tarefa(id_tarefa)

    assert tarefa["titulo"] == "Tarefa atualizada"
    assert tarefa["status"] == "Em Progresso"


def test_excluir_tarefa():
    id_tarefa = models.criar_tarefa("Excluir", "Teste")

    models.excluir_tarefa(id_tarefa)

    assert models.buscar_tarefa(id_tarefa) is None


def test_titulo_vazio():
    with pytest.raises(ValueError):
        models.criar_tarefa("", "Descrição")


def test_status_invalido():
    id_tarefa = models.criar_tarefa("Teste", "Descrição")

    with pytest.raises(ValueError):
        models.atualizar_tarefa(
            id_tarefa,
            "Teste",
            "Descrição",
            "Status inválido"
        )


def test_pagina_inicial():
    with app.test_client() as cliente:
        resposta = cliente.get("/")

        assert resposta.status_code == 200
        assert b"TechFlow" in resposta.data


# Testes da mudanca de escopo: prioridade das tarefas.

def test_criar_tarefa_prioridade_alta():
    id_tarefa = models.criar_tarefa(
        "Entrega urgente", "Resolver atraso", "Alta"
    )

    tarefa = models.buscar_tarefa(id_tarefa)

    assert tarefa["prioridade"] == "Alta"


def test_prioridade_padrao():
    id_tarefa = models.criar_tarefa("Teste", "Descrição")

    tarefa = models.buscar_tarefa(id_tarefa)

    assert tarefa["prioridade"] == "Média"


def test_atualizar_prioridade():
    id_tarefa = models.criar_tarefa(
        "Teste", "Descrição", "Baixa"
    )

    models.atualizar_tarefa(
        id_tarefa,
        "Teste",
        "Descrição",
        "A Fazer",
        "Alta"
    )

    tarefa = models.buscar_tarefa(id_tarefa)

    assert tarefa["prioridade"] == "Alta"


def test_prioridade_invalida():
    with pytest.raises(ValueError):
        models.criar_tarefa(
            "Teste", "Descrição", "Invalida"
        )


def test_ordem_das_prioridades():
    models.criar_tarefa("Tarefa baixa", "Teste", "Baixa")
    models.criar_tarefa("Tarefa alta", "Teste", "Alta")
    models.criar_tarefa("Tarefa media", "Teste", "Média")

    tarefas = models.listar_tarefas()

    prioridades = [tarefa["prioridade"] for tarefa in tarefas]

    assert prioridades == ["Alta", "Média", "Baixa"]


def test_cadastro_web_com_prioridade():
    with app.test_client() as cliente:
        resposta = cliente.post(
            "/tarefas",
            data={
                "titulo": "Entrega urgente",
                "descricao": "Resolver atraso",
                "prioridade": "Alta"
            },
            follow_redirects=True
        )

        assert resposta.status_code == 200

    tarefas = models.listar_tarefas()

    assert len(tarefas) == 1
    assert tarefas[0]["prioridade"] == "Alta"
