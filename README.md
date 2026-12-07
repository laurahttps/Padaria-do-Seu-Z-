# 🥖 Padaria do Seu Zé — Website Institucional

Um site institucional e responsivo desenvolvido para simular a presença online, catálogo de produtos e formulário de atendimento de uma padaria local.

> 📌 **Projeto de Aprendizado:** Desenvolvido para consolidar conceitos fundamentais de desenvolvimento Web Front-end, manipulação de formulários e estrutura semântica.

---

## 🚀 Tecnologias Utilizadas

* **HTML5:** Estruturação semântica da aplicação (`<header>`, `<nav>`, `<main>`, `<footer>`, formulários e mídias).
* **CSS3:** Estilização visual, tipografia e layout.
* **JavaScript:** Interatividade da interface e manipulação do DOM.
* **Project IDX / Firebase Studio:** Ambiente de desenvolvimento e prototipagem.

---

## ⚙️ Funcionalidades do Projeto

- [x] **Catálogo Interativo:** Exibição de produtos categorizados (Pães, Doces, Salgados e Bebidas).
- [x] **Formulário de Contato & Feedback:** Captura de dados do usuário com campos validados (Nome, E-mail, Telefone e Assunto).
- [x] **Mídia Integrada:** Seção institucional com exibição de vídeos do ambiente e experiência da padaria.
- [x] **Multi-páginas:** Navegação entre telas de cadastro, contato, pedidos e histórico (`index`, `cadastro`, `contato`, `feedback`, `pedidospp`).

---

## 💡 Aprendizados e Conceitos Aplicados

Durante o desenvolvimento deste projeto, foram praticados:
1. Semântica HTML para melhor acessibilidade e estrutura de código.
2. Organização e modularização de arquivos (`/CSS`, `/JS`, `/IMAGES`, `/VIDEOS`).
3. Construção de formulários funcionais no Front-end com múltiplos tipos de entrada (`inputs`, `selects`, `textareas`).

---

## 🌐 Veja online

O site está publicado no GitHub Pages: **https://laurahttps.github.io/Padaria-do-Seu-Z-/**

---

## 🛠️ Como Executar o Projeto

1. Clone este repositório:
   ```bash
   git clone https://github.com/laurahttps/Padaria-do-Seu-Z-.git
   ```
2. Entre na pasta do projeto:
   ```bash
   cd Padaria-do-Seu-Z-
   ```
3. Abra o arquivo `index.html` no navegador (ou use a extensão Live Server do VS Code).

---

## 🚧 Status do Projeto & Próximos Passos

O projeto encontra-se em fase de aprimoramento contínuo. 

**Próximas melhorias planejadas:**
- [ ] Implementação de responsividade avançada para dispositivos móveis (Mobile-first).
- [ ] Validação de formulários via JavaScript no Front-end.
- [x] API REST de pedidos (Python + FastAPI + SQLite) integrada ao formulário.

---

## 👩‍💻 Autora

**Laura Muniz de Castro** · [LinkedIn](https://www.linkedin.com/in/lauramunizdecastro) · [GitHub](https://github.com/laurahttps)


## API de Pedidos (FastAPI + SQLite)

API REST que recebe os pedidos do formulário `pedidospp.html` e salva em um banco SQLite.

Rotas: `POST /pedidos`, `GET /pedidos`, `GET /pedidos/{id}`, `PATCH /pedidos/{id}/status`, `DELETE /pedidos/{id}`, `GET /relatorios/por-tipo`.

Como rodar:

```bash
cd api
python -m venv .venv
.venv\Scripts\activate   # Windows (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
uvicorn main:app --reload
```

Depois abra http://127.0.0.1:8000/docs para testar as rotas.
