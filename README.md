# 🎮 PS Catálogo - Catálogo de Jogos

Trabalho prático desenvolvido para a disciplina de desenvolvimento web. A aplicação consiste em um catálogo interativo para cadastro, listagem, edição e exclusão (CRUD) de jogos eletrônicos, categorizados por plataformas.

---

## 👥 Integrantes do Grupo
* **Moisés**
* **Luis Henrique**
* **Arthur Rodrigues**

---

## 🎨 Tema Escolhido: PlayStation Plus (Premium/Deluxe)
O design visual da aplicação foi completamente redefinido para simular a interface premium do serviço **PlayStation Plus** da Sony, utilizando os seguintes elementos de estilo:
* **Paleta de Cores**: Tons escuros de azul e preto como base (`#050a14`, `#0c1833`), combinados com o clássico **Azul PlayStation** (`#0072ce`) e o marcante **Dourado PlayStation Plus** (`#ffd100`) para elementos de destaque e botões principais.
* **Tipografia**: Utilização da fonte **Inter** para uma estética limpa, moderna e legível, semelhante a interfaces de consoles de jogos.
* **Efeitos e Animações**: Bordas com gradientes luminosos (efeito neon), botões estilo pílula com sombras coloridas (*glow*), badges para destacar as plataformas e linhas de tabela translúcidas (*glassmorphism*) que mudam suavemente de cor ao passar o mouse.
* **Padrões Geométricos**: Fundo com o clássico padrão dos símbolos do PlayStation (`▲ ● ✖ ■`) flutuando discretamente na tela.

---

## 📸 Demonstração da Aplicação

### Tela Principal (Listagem)

<img src="static/screenshots/Captura%20de%20tela%20de%202026-07-04%2021-03-10.png" alt="Tela Principal" width="700">

### Cadastro de Jogos

<img src="static/screenshots/Captura%20de%20tela%20de%202026-07-04%2021-03-33.png" alt="Cadastro de Jogos" width="700">

### Editar Jogos

<img src="static/screenshots/Captura%20de%20tela%20de%202026-07-04%2021-03-25.png" alt="Editar Jogos" width="700">

---

## 🛠️ Tecnologias Utilizadas
* **Backend**: Python, FastAPI, Uvicorn e Jinja2 (Templates HTML)
* **Banco de Dados**: PostgreSQL / Supabase (via SQLAlchemy)
* **Frontend**: HTML5, CSS3 (Vanilla CSS customizado)
* **Gerenciador de Dependências**: `uv`

---

## 🚀 Como Executar o Projeto

1. Certifique-se de ter o `uv` instalado.
2. Ative o ambiente virtual:
   ```bash
   source .venv/bin/activate
   ```
3. Instale as dependências (caso não estejam instaladas):
   ```bash
   uv sync
   ```
4. Execute o servidor de desenvolvimento:
   ```bash
   task run
   # ou diretamente: fastapi dev main.py
   ```
5. Acesse a aplicação no navegador em `http://127.0.0.1:8000`.