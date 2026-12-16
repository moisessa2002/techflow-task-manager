
from flask import Flask

# Inicializa a aplicacao Flask
app = Flask(__name__)


# Rota principal do sistema
@app.route("/")
def index():
    return """
    <h1>TechFlow - Gerenciamento Agil de Tarefas</h1>
    <h2>Sistema funcionando com sucesso!</h2>
    <p>Desenvolvido por Moises Silva Almeida.</p>
    <p>TechFlow Solutions - Engenharia de Software.</p>
    """


# Executa o servidor local
if __name__ == "__main__":
    app.run(debug=True)
