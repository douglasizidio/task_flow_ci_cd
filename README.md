# Task Flow

![CI](https://github.com/douglasizidio/task_flow_ci_cd/actions/workflows/ci.yml/badge.svg)

Gerenciador de tarefas simples em Python, desenvolvido como projeto base para demonstração de pipeline de Integração Contínua com GitHub Actions.

---

## Sobre o Projeto

**Task Flow** é uma biblioteca Python que expõe a classe `TaskManager`, permitindo criar, listar, concluir e remover tarefas em memória. O foco do projeto é servir como base funcional para configuração e demonstração de um pipeline de CI completo.

Funcionalidades:
- Adicionar tarefas com título e descrição opcional
- Listar todas as tarefas ou apenas as pendentes
- Marcar tarefas como concluídas
- Remover tarefas
- Consultar estatísticas (total, concluídas, pendentes)

---

## Instalação e Uso Local

**Pré-requisitos:** Python 3.10+

```bash
# Clone o repositório
git clone https://github.com/douglasizidio/task_flow_ci_cd.git
cd task_flow

# (Opcional) Crie um ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows

# Instale as dependências
pip install -r requirements.txt

# Execute o demo
python main.py
```

Saída esperada do demo:

```
=== Task Flow Demo ===

Tasks added:
  [1] Learn GitHub Actions — pending
  [2] Write unit tests — pending
  [3] Push to GitHub — pending

After completing first two tasks:
  Total: 3 | Completed: 2 | Pending: 1

Pending tasks only:
  [3] Push to GitHub
```

---

## Como Executar os Testes

```bash
# Rodar todos os testes com saída detalhada
pytest tests/ -v

# Rodar linting
flake8 task_flow/ tests/ --max-line-length=100
```

A suíte cobre 17 casos de teste, incluindo:
- Adição de tarefas simples e com descrição
- Unicidade de IDs entre múltiplas tarefas
- Listagem vazia, completa e filtrada por pendentes
- Conclusão e remoção de tarefas existentes e inexistentes
- Estatísticas com estado misto
- Persistência de estado entre operações

---

## Pipeline de CI

### Badge de Status

O badge no topo deste README reflete o estado atual do pipeline. Após criar o repositório, substitua `SEU_USUARIO` pelo seu nome de usuário do GitHub na URL do badge.

### Estrutura do Workflow

O arquivo `.github/workflows/ci.yml` define um job chamado `test` que executa automaticamente em todo `push` ou `pull_request` direcionado à branch `main`.

**Matrix de versões Python:** `3.10`, `3.11`, `3.12`

Isso significa que a cada push, o GitHub Actions executa **3 jobs em paralelo**, um para cada versão do Python, garantindo compatibilidade ampla.

**Steps de cada job:**
1. `actions/checkout@v4` — faz checkout do código
2. `actions/setup-python@v5` — configura a versão Python da matrix
3. **Install dependencies** — atualiza pip e instala `pytest` e `flake8`
4. **Run tests** — executa `pytest tests/ -v --tb=short`
5. **Lint with flake8** — verifica estilo e qualidade do código

Para visualizar a execução: acesse a aba **Actions** do repositório no GitHub.

---

## Reflexão Técnica

### Decisões técnicas relevantes na construção do pipeline

A principal decisão foi adotar uma **matrix de versões Python** (3.10, 3.11, 3.12) em vez de testar em uma única versão. Isso triplica a cobertura de compatibilidade com custo zero adicional de infraestrutura, já que os jobs rodam em paralelo. A escolha de `ubuntu-latest` como runner garante um ambiente Linux reproduzível e alinhado com ambientes de produção típicos. O uso de `actions/checkout@v4` e `actions/setup-python@v5` (versões mais recentes) assegura acesso às últimas melhorias de segurança e desempenho dessas actions. A separação dos steps de instalação, teste e lint em etapas distintas facilita a identificação rápida de onde uma falha ocorreu, sem necessidade de ler logs completos.

### Impactos da ausência de testes automatizados

Sem testes automatizados, cada merge para a branch principal depende de validação manual, que é propensa a erros e não escala. Regressões ficam invisíveis até atingirem produção — uma função que funcionava pode quebrar silenciosamente após uma refatoração aparentemente inofensiva. O custo de correção aumenta exponencialmente com o tempo: um bug detectado em CI custa minutos para corrigir; o mesmo bug em produção pode custar horas de debugging, rollback de deployments e impacto direto ao usuário final. Além disso, a ausência de testes desincentiva refatorações necessárias, pois o desenvolvedor não tem garantia de que mudanças estruturais não quebraram comportamentos existentes — gerando acúmulo de dívida técnica.

### Possibilidades de evolução para Entrega Contínua (CD)

O pipeline atual cobre apenas a fase de Integração Contínua. Para evoluir para CD, o próximo passo seria adicionar um job de `deploy` condicional (executando apenas em push para `main`, após o job de testes passar). Para uma biblioteca Python, isso significaria publicar automaticamente no PyPI usando `trusted publishing` via OIDC. Para uma aplicação web, seria possível construir uma imagem Docker e fazer push para um registry (Docker Hub, GHCR) e acionar um redeploy via webhook em plataformas como Railway, Render ou um cluster Kubernetes. A adição de relatórios de cobertura de código (via `pytest-cov` + Codecov) também seria um passo intermediário valioso, tornando visível quando novas funcionalidades não são acompanhadas de testes.

### Riscos técnicos mitigados pela Integração Contínua

O CI mitiga diretamente quatro categorias de risco: **(1) Regressões silenciosas** — testes automatizados garantem que funcionalidades existentes continuam operando após cada mudança; **(2) Incompatibilidade de ambiente** — a matrix de versões Python detecta dependências de comportamento específico de versão que não seriam percebidas testando localmente em apenas uma versão; **(3) Degradação de qualidade de código** — o flake8 no pipeline impede que código fora dos padrões seja integrado, mantendo a base de código consistente independentemente do desenvolvedor que fez a mudança; **(4) Integração tardia** — ao validar cada push individualmente, o CI elimina o "integration hell" de projetos onde branches longas acumulam divergências e geram conflitos complexos ao tentar unificar o trabalho de múltiplos desenvolvedores.
