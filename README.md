
# TechFlow - Gerenciamento Ágil de Tarefas

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-Web-black)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue)
![Testes](https://img.shields.io/badge/Testes-14%20aprovados-brightgreen)
![Flake8](https://img.shields.io/badge/Flake8-Aprovado-brightgreen)
![CI](https://github.com/moisessa2002/techflow-task-manager/actions/workflows/ci.yml/badge.svg)
![Status](https://img.shields.io/badge/Status-Funcional-brightgreen)

## 1. Sobre o projeto

O TechFlow é um sistema web de gerenciamento ágil de tarefas desenvolvido pela empresa fictícia TechFlow Solutions para uma startup de logística.

Seu objetivo é organizar atividades, acompanhar o fluxo de trabalho, priorizar tarefas críticas e melhorar a produtividade da equipe.

O projeto foi desenvolvido como atividade acadêmica da disciplina de Engenharia de Software.

## 2. Objetivos

- Aplicar conceitos de Engenharia de Software.
- Utilizar metodologias ágeis.
- Implementar um sistema web funcional.
- Organizar atividades utilizando Kanban.
- Aplicar controle de versão com Git e GitHub.
- Implementar testes automatizados e integração contínua.
- Aplicar boas práticas de segurança e qualidade.
- Gerenciar mudanças de escopo.

## 3. Escopo inicial

O escopo inicial contemplava:

- Cadastro de tarefas.
- Consulta de tarefas.
- Edição de tarefas.
- Exclusão de tarefas.
- Atualização do status das tarefas.
- Visualização das atividades em um quadro Kanban.

## 4. Mudança de escopo

Durante a simulação do desenvolvimento, o cliente solicitou uma funcionalidade adicional para identificar tarefas críticas e melhorar a organização das atividades logísticas.

A solicitação foi registrada na Issue #18 e adicionada ao quadro Kanban do GitHub Projects.

### Nova funcionalidade

Implementação de três níveis de prioridade:

| Prioridade | Descrição |
|---|---|
| Alta | Atividades urgentes e críticas |
| Média | Atividades de importância normal |
| Baixa | Atividades menos urgentes |

### Justificativa

A classificação por prioridade facilita a identificação de tarefas urgentes, auxilia na tomada de decisões e melhora o gerenciamento das atividades da startup de logística.

### Alterações realizadas

- Inclusão do campo prioridade no banco SQLite.
- Atualização do banco sem excluir os registros existentes.
- Inclusão da prioridade no formulário de cadastro.
- Inclusão da prioridade na página de edição.
- Exibição de indicadores coloridos no Kanban.
- Ordenação das tarefas por prioridade.
- Implementação de seis novos testes automatizados.

A mudança foi desenvolvida na branch `feat/prioridade-tarefas`, utilizando o fluxo de controle de versões e integração contínua.

[Consultar Issue #18](https://github.com/moisessa2002/techflow-task-manager/issues/18)

## 5. Metodologia ágil

O projeto utiliza a metodologia Kanban, aplicando os conceitos de organização visual, acompanhamento das atividades e adaptação às mudanças.

O GitHub Projects possui três colunas:

- Todo: A Fazer.
- In Progress: Em Progresso.
- Done: Concluído.

O planejamento inicial foi organizado em três etapas:

- Planejamento e configuração.
- Desenvolvimento do sistema.
- Qualidade e documentação.

Posteriormente, foi adicionada a tarefa de mudança de escopo.

[Acessar quadro Kanban](https://github.com/users/moisessa2002/projects/1/views/1)

## 6. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.12 | Linguagem de programação |
| Flask | Framework web |
| SQLite | Banco de dados |
| HTML5 | Estrutura da interface |
| CSS3 | Estilização |
| JavaScript | Confirmação de exclusão |
| Pytest | Testes automatizados |
| Flake8 | Análise estática do código |
| CodeQL | Análise de segurança |
| Git e GitHub | Controle de versão |
| GitHub Actions | Integração contínua |
| GitHub Projects | Gerenciamento ágil |

## 7. Arquitetura do sistema

O sistema está organizado em três camadas:

- Apresentação: HTML, CSS e templates Jinja2.
- Aplicação: servidor Flask e rotas HTTP.
- Persistência: funções Python e banco de dados SQLite.

## 8. Estrutura do projeto

```text
techflow-task-manager/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── workflows/
├── docs/
│   └── diagramas/
├── src/
│   ├── static/
│   │   └── style.css
│   ├── templates/
│   │   ├── index.html
│   │   └── editar.html
│   ├── app.py
│   └── models.py
├── tests/
│   └── test_models.py
├── README.md
├── CHANGELOG.md
├── requirements.txt
└── .gitignore
```

## 9. Instalação e execução

### Clonar o repositório

```powershell
git clone https://github.com/moisessa2002/techflow-task-manager.git
cd techflow-task-manager
```

### Criar o ambiente virtual

```powershell
py -3.12 -m venv .venv
```

### Instalar as dependências

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Executar o sistema

```powershell
.\.venv\Scripts\python.exe -m src.app
```

Acesse pelo navegador:

http://127.0.0.1:5000

O banco SQLite será criado ou atualizado automaticamente na inicialização do sistema.

## 10. Testes automatizados

Os testes estão localizados em `tests/test_models.py`.

| Indicador | Resultado |
|---|---|
| Testes iniciais | 8 |
| Novos testes de prioridade | 6 |
| Total de testes | 14 |
| Testes aprovados localmente | 14 |
| Testes reprovados | 0 |
| Taxa de aprovação | 100% |
| Tempo registrado | 0,39 segundos |

### Executar os testes

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Os testes utilizam um banco temporário para preservar os registros do sistema.

## 11. Qualidade de código

A análise estática é realizada com Flake8.

```powershell
.\.venv\Scripts\python.exe -m flake8 src tests
```

A última execução local não apresentou erros.

## 12. Integração contínua

O GitHub Actions automatiza as seguintes atividades:

- Configuração do Python.
- Instalação das dependências.
- Análise de código com Flake8.
- Execução dos testes automatizados com Pytest.

O workflow está localizado em `.github/workflows/ci.yml`.

[Acompanhar GitHub Actions](https://github.com/moisessa2002/techflow-task-manager/actions)

## 13. Segurança de software

O CodeQL foi utilizado para identificar vulnerabilidades no código-fonte.

Na verificação anterior à mudança de escopo:

- 4 alertas foram identificados.
- 4 alertas foram corrigidos.
- Nenhum dos quatro alertas permaneceu aberto.

As correções incluíram:

- Desativação do modo debug do Flask.
- Tratamento seguro das mensagens de exceção.
- Definição de permissões no GitHub Actions.

## 14. Proteção da branch principal

A branch `main` possui regras de proteção:

- Integração por Pull Requests.
- Verificação obrigatória de qualidade.
- Resolução de conversas antes do merge.
- Proteção contra exclusão e force push.

## 15. Documentação

- [Diagramas UML](./docs/diagramas/)
- [Wiki do projeto](https://github.com/moisessa2002/techflow-task-manager/wiki)
- [CHANGELOG](./CHANGELOG.md)
- [Release inicial v1.0.0](https://github.com/moisessa2002/techflow-task-manager/releases/tag/v1.0.0)
- [Pull Requests](https://github.com/moisessa2002/techflow-task-manager/pulls)
- [Issues](https://github.com/moisessa2002/techflow-task-manager/issues)

A Release v1.0.0 representa a versão anterior à implementação dos níveis de prioridade.

## 16. Desenvolvedor

**Moises Silva Almeida**

- Curso: Análise e Desenvolvimento de Sistemas.
- Disciplina: Engenharia de Software.
- Instituição: UNIFECAF.
- Ano: 2026.

---

Projeto desenvolvido para fins acadêmicos.
