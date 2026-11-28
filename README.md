# Automação de Testes E2E — SauceDemo

![CI](https://github.com/DiogenesHenicka/saucedemo-playwright-pytest/actions/workflows/tests.yml/badge.svg)

Projeto de portfólio de **QA / automação de testes de UI** contra o site de demonstração
[saucedemo.com](https://www.saucedemo.com), escrito em Python com Playwright e pytest.

## 🎬 Demonstração

Teste de compra completa rodando sozinho (login → produtos → carrinho → checkout → pedido confirmado):

![Demonstração do teste de checkout](docs/img/demo-checkout.gif)

[▶️ Ver em MP4](docs/videos/checkout-completo.mp4)

## 🎯 Objetivo

Demonstrar boas práticas de automação de testes web:

- **Page Object Model** — cada tela tem sua classe em `pages/`, e os testes só descrevem o comportamento esperado
- **Seletores estáveis** — uso exclusivo dos atributos `data-test` do site (via `get_by_test_id`)
- **Sem `sleep` fixo** — apenas as esperas automáticas do Playwright (`expect`, auto-wait nas ações)
- **Data-driven** — massa de dados em JSON (`data/`) alimentando `pytest.mark.parametrize`
- **Testes independentes** — cada teste roda em um contexto de browser novo e faz o próprio login
- **Marcadores** `smoke` e `regression` para rodar subconjuntos
- **Evidências nas falhas** — screenshot embutido no relatório HTML + trace do Playwright
- **CI** com GitHub Actions publicando o relatório como artefato

## 🧰 Tecnologias

| Ferramenta | Uso |
|---|---|
| Python 3.11+ | Linguagem |
| pytest | Runner, fixtures, parametrização e marcadores |
| pytest-playwright / Playwright | Automação do browser |
| pytest-html | Relatório HTML com screenshot das falhas |
| GitHub Actions | Integração contínua |

## 🚀 Como instalar e rodar localmente

```bash
# 1. Criar e ativar o ambiente virtual
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux/macOS

# 2. Instalar dependências e o browser
pip install -r requirements.txt
python -m playwright install chromium

# 3. Rodar todos os testes (headless)
pytest
```

O relatório é gerado em `reports/report.html`.

Opções úteis:

```bash
pytest --headed                    # ver o browser executando
pytest --headed --slowmo 500       # em câmera lenta
pytest --browser firefox           # outro browser (instale antes com playwright install firefox)
pytest tests/test_login.py         # apenas um arquivo
pytest -k "ordenacao"              # filtrar por nome do teste
```

### Gravando vídeos dos testes

```bash
pytest -m smoke --video on --slowmo 600 --output demo-videos
```

Cada teste gera um `video.webm` (1280x720) em `demo-videos/<teste>/`.

## 🏷️ Rodando por marcador

```bash
pytest -m smoke                    # apenas os cenários críticos
pytest -m regression               # suíte completa de regressão
pytest -m "regression and not smoke"   # só os cenários extras
```

No GitHub Actions também é possível disparar manualmente (**Run workflow**) informando o marcador.

## 📁 Estrutura do projeto

```
├── .github/workflows/tests.yml   # pipeline de CI
├── conftest.py                   # fixtures (login, páginas) e hook de screenshot na falha
├── pytest.ini                    # base_url, marcadores e opções padrão (relatório, trace)
├── requirements.txt
├── data/                         # massa de dados (JSON) + helper load_json
│   ├── users.json
│   ├── products.json
│   └── checkout.json
├── pages/                        # Page Objects
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
└── tests/
    ├── test_login.py
    ├── test_inventory.py
    ├── test_cart.py
    └── test_checkout.py
```

## ✅ Cenários cobertos

**Login** (`test_login.py`)
- Login válido com `standard_user` redireciona para a página de produtos `smoke`
- Login inválido exibe a mensagem correta (parametrizado): usuário bloqueado, senha inválida, usuário inexistente, campos vazios, senha vazia

**Inventário** (`test_inventory.py`)
- Adicionar produto atualiza o contador do carrinho e troca o botão para "Remove" `smoke`
- Contador reflete 1, 3 e 6 produtos adicionados (parametrizado)
- Remover produtos decrementa o contador até sumir
- Ordenação por nome A-Z / Z-A e por preço crescente / decrescente, validando a ordem real da lista

**Carrinho** (`test_cart.py`)
- Carrinho contém exatamente os itens adicionados (1, 3 e todos) `smoke`
- Remoção de item no carrinho atualiza lista e contador
- "Continue Shopping" volta à listagem mantendo os itens

**Checkout** (`test_checkout.py`)
- Fluxo completo até "Thank you for your order!" e carrinho zerado `smoke`
- Campos obrigatórios vazios: nome, sobrenome, CEP e todos (parametrizado)
- Subtotal = soma dos preços dos itens **e** Total = Subtotal + Imposto (1, 3 e todos os itens)

**Total: 28 testes** — 6 marcados como `smoke`.

## 🔍 Evidências de falha

Quando um teste falha:

- um **screenshot** da página é embutido no `reports/report.html`
- o **trace** do Playwright é salvo em `test-results/<teste>/trace.zip` — abra com:

```bash
playwright show-trace test-results/<pasta-do-teste>/trace.zip
```

No CI, o relatório é publicado sempre como artefato `relatorio-html`, e os traces como `traces-falhas` quando há falha.

## 🖼️ Prints do relatório

> Adicione aqui os prints em `docs/img/`.

![Relatório - visão geral](docs/img/relatorio-geral.png)
![Relatório - falha com screenshot](docs/img/relatorio-falha.png)
