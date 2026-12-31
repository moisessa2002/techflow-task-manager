
# TechFlow - Gerenciamento Ágil de Tarefas

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-Web-black)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue)
![Testes](https://img.shields.io/badge/Testes-8%20aprovados-brightgreen)
![Flake8](https://img.shields.io/badge/Flake8-Aprovado-brightgreen)
![CodeQL](https://img.shields.io/badge/CodeQL-0%20alertas%20abertos-brightgreen)
![Versão](https://img.shields.io/badge/Versão-v1.0.0-blue)
![Status](https://img.shields.io/badge/Status-Funcional-brightgreen)
![CI](https://github.com/moisessa2002/techflow-task-manager/actions/workflows/ci.yml/badge.svg)

## Sobre o projeto

O TechFlow é um sistema web de gerenciamento ágil de tarefas desenvolvido para a empresa fictícia TechFlow Solutions, uma startup do setor de logística.

O sistema tem como objetivo organizar atividades, acompanhar o fluxo de trabalho, priorizar tarefas e melhorar a produtividade da equipe.

O projeto foi desenvolvido como atividade acadêmica da disciplina de Engenharia de Software do curso de Análise e Desenvolvimento de Sistemas.

## Objetivos

- Aplicar conceitos de Engenharia de Software.
- Utilizar metodologias ágeis.
- Gerenciar tarefas por meio de um quadro Kanban.
- Implementar um sistema web funcional.
- Utilizar controle de versão com Git e GitHub.
- Implementar testes automatizados e integração contínua.
- Aplicar boas práticas de segurança e qualidade de software.

## Funcionalidades implementadas

- Cadastro de tarefas.
- Consulta e listagem de tarefas.
- Edição de tarefas.
- Exclusão de tarefas.
- Atualização do status das tarefas.
- Visualização das atividades em um quadro Kanban.
- Dashboard com indicadores de acompanhamento.
- Armazenamento de informações em banco de dados SQLite.
- Validação dos dados das tarefas.

## Metodologia ágil

O projeto utiliza a metodologia Kanban, com o GitHub Projects para organizar e acompanhar as atividades.

O fluxo de trabalho é dividido em três colunas:

| Coluna | Descrição |
|---|---|
| A Fazer | Atividades aguardando desenvolvimento |
| Em Progresso | Atividades em desenvolvimento |
| Concluído | Atividades finalizadas |

O planejamento também foi organizado em três sprints:

- Sprint 1: Planejamento e configuração.
- Sprint 2: Desenvolvimento do sistema.
- Sprint 3: Qualidade e documentação.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.12 | Linguagem de programação |
| Flask | Framework web |
| SQLite | Banco de dados |
| HTML5 | Estrutura da interface |
| CSS3 | Estilização da interface |
| JavaScript | Interatividade |
| Pytest | Testes automatizados |
| Flake8 | Análise de qualidade do código |
| CodeQL | Análise de segurança |
| Git e GitHub | Controle de versão |
| GitHub Actions | Integração contínua |
| GitHub Projects | Gerenciamento ágil |

## Arquitetura do sistema

O sistema está organizado em três camadas:

- Apresentação: interface web e quadro Kanban.
- Aplicação: processamento das requisições e regras de negócio.
- Persistência: armazenamento das tarefas no SQLite.

## Documentação UML

O projeto possui documentação dos seguintes diagramas:

- Diagrama de Casos de Uso.
- Diagrama de Sequência.
- Diagrama de Componentes.

Os arquivos estão disponíveis na pasta [docs](./docs).

## Instalação e execução

### 1. Clonar o repositório

```bash
git clone https://github.com/moisessa2002/techflow-task-manager.git
cd techflow-task-manager
```

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual no Windows

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 5. Executar o sistema

```bash
python -m src.app
```

### 6. Acessar pelo navegador

http://127.0.0.1:5000

## Testes automatizados

Para executar os testes:

```bash
python -m pytest -v
```

### Resultados obtidos

| Indicador | Resultado |
|---|---|
| Total de testes | 8 |
| Testes aprovados | 8 |
| Testes reprovados | 0 |
| Taxa de aprovação | 100% |

## Qualidade de código

A análise estática é realizada com Flake8.

```bash
python -m flake8 src tests
```

Na última verificação local, nenhuma irregularidade foi reportada.

## Integração contínua

O GitHub Actions automatiza as verificações de qualidade do projeto.

O workflow realiza:

- Configuração do ambiente Python.
- Instalação das dependências.
- Análise de código com Flake8.
- Execução dos testes automatizados com Pytest.

As verificações são executadas em eventos de push e Pull Request.

## Segurança de software

O CodeQL foi configurado para identificar possíveis vulnerabilidades no código-fonte.

### Resultados da análise

| Indicador | Resultado |
|---|---|
| Alertas identificados inicialmente | 4 |
| Alertas corrigidos | 4 |
| Alertas abertos após as correções | 0 |

### Correções realizadas

- Desativação do modo debug do Flask.
- Prevenção da exposição de informações por exceções.
- Definição de permissões no workflow do GitHub Actions.

## Proteção da branch principal

A branch `main` possui regras de proteção:

- Utilização de Pull Requests.
- Verificação obrigatória dos testes automatizados.
- Resolução das conversas antes do merge.
- Proteção contra exclusão e force push.

O Pull Request #15 demonstrou o processo de integração de alterações, com cinco verificações aprovadas e integração concluída sem conflitos.

## Documentação do projeto

A documentação complementar está disponível na Wiki:

- Visão geral do projeto.
- Backlog do Produto.
- Planejamento de Sprints.
- Arquitetura e Diagramas UML.
- Testes e Controle de Qualidade.

[Acessar Wiki do projeto](https://github.com/moisessa2002/techflow-task-manager/wiki)

## Versionamento

A primeira versão oficial do sistema foi publicada como v1.0.0.

- [Release v1.0.0](https://github.com/moisessa2002/techflow-task-manager/releases/tag/v1.0.0)
- [Histórico de alterações - CHANGELOG](./CHANGELOG.md)
- [GitHub Actions](https://github.com/moisessa2002/techflow-task-manager/actions)
- [Pull Request #15](https://github.com/moisessa2002/techflow-task-manager/pull/15)

## Status do projeto

Sistema funcional, com as principais funcionalidades implementadas, testes automatizados aprovados e documentação publicada.

## Desenvolvedor

**Moises Silva Almeida**

- Curso: Análise e Desenvolvimento de Sistemas.
- Disciplina: Engenharia de Software.
- Instituição: UNIFECAF.
- Ano: 2026.

---

Projeto desenvolvido para fins acadêmicos.
