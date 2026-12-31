
from flask import Flask, render_template, request, redirect, url_for

from src.models import (
    inicializar_banco,
    criar_tarefa,
    listar_tarefas,
    buscar_tarefa,
    atualizar_tarefa,
    excluir_tarefa
)


app = Flask(__name__)


@app.route("/")
def index():
    tarefas = listar_tarefas()
    return render_template("index.html", tarefas=tarefas)


@app.route("/tarefas", methods=["POST"])
def cadastrar():
    titulo = request.form.get("titulo", "")
    descricao = request.form.get("descricao", "")
    prioridade = request.form.get("prioridade", "Média")

    try:
        criar_tarefa(titulo, descricao, prioridade)
    except ValueError:
        return "Dados invalidos para cadastro da tarefa.", 400

    return redirect(url_for("index", sucesso=1))


@app.route("/tarefas/<int:id_tarefa>/editar", methods=["GET", "POST"])
def editar(id_tarefa):
    tarefa = buscar_tarefa(id_tarefa)

    if tarefa is None:
        return "Tarefa nao encontrada.", 404

    if request.method == "POST":
        titulo = request.form.get("titulo", "")
        descricao = request.form.get("descricao", "")
        status = request.form.get("status", "")
        prioridade = request.form.get(
            "prioridade", tarefa["prioridade"]
        )

        try:
            atualizado = atualizar_tarefa(
                id_tarefa,
                titulo,
                descricao,
                status,
                prioridade
            )
        except ValueError:
            return "Dados invalidos para atualizar a tarefa.", 400

        if not atualizado:
            return "Tarefa nao encontrada.", 404

        return redirect(url_for("index", atualizado=1))

    return render_template("editar.html", tarefa=tarefa)


@app.route("/tarefas/<int:id_tarefa>/excluir", methods=["POST"])
def excluir(id_tarefa):
    excluido = excluir_tarefa(id_tarefa)

    if not excluido:
        return "Tarefa nao encontrada.", 404

    return redirect(url_for("index", excluido=1))


if __name__ == "__main__":
    inicializar_banco()
    app.run(debug=False)
