
from flask import Flask, render_template, request, redirect, url_for
from src.models import inicializar_banco, criar_tarefa

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/tarefas", methods=["POST"])
def cadastrar():
    titulo = request.form.get("titulo", "")
    descricao = request.form.get("descricao", "")

    try:
        criar_tarefa(titulo, descricao)
    except ValueError as erro:
        return str(erro), 400

    return redirect(url_for("index", sucesso=1))


if __name__ == "__main__":
    inicializar_banco()
    app.run(debug=True)
