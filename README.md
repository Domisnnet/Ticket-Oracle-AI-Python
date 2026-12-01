![Repo Size](https://img.shields.io/github/repo-size/Domisnnet/Ticket-Oracle-AI-Python?style=flat&label=REPO%20SIZE&labelColor=2d333b&color=0969da)
![Stars](https://img.shields.io/github/stars/Domisnnet/Ticket-Oracle-AI-Python?style=flat&label=STARS&labelColor=2d333b&color=0969da)
![Last Commit](https://img.shields.io/github/last-commit/Domisnnet/Ticket-Oracle-AI-Python?style=flat&label=LAST%20COMMIT&labelColor=2d333b&color=2ea44f)
![Version](https://img.shields.io/badge/Version-1.0.0-0969da?style=flat&label=VERSION&labelColor=2d333b&color=0969da&logo=python&logoColor=white)

<h2 id="sobre-o-projeto">1. ⭐ Ticket Oracle - AI Python 🔗</h2>

![Status do Deploy](https://img.shields.io/badge/Status-Online-brightgreen?style=flat&logo=render&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-4285F4?style=flat-square&logo=google&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=flat-square&logo=render&logoColor=black)
![Licença MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)
![Imagem Ticket](src/assets/images/ticket-oracle.png)

> Bem-vindo ao repositório Oficial do **Ticket Oracle**! Este é um triador inteligente de tickets feito com `Python` + `Streamlit` + `Google Gemini`, hospedado no **Render**. O projeto analisa o texto de um ticket e devolve decisão, urgência, campos faltantes e resposta sugerida, com histórico da sessão e modo Capivara.

---

## 📚 Tabela de Conteúdo

| 💻 O Projeto | 🛠 Técnico | 🤝 Comunidade |
| :-----------: | :-------: | :------------: |
| [![1. Sobre](https://img.shields.io/badge/1%20-%20Sobre-4CAF50)](#sobre-o-projeto) | [![5. Destaques](https://img.shields.io/badge/5%20-%20Destaques-607D8B)](#destaques-tecnicos) | [![9. Código](https://img.shields.io/badge/9%20-%20Código-795548)](#codigo-fonte) |
| [![2. Techs](https://img.shields.io/badge/2%20-%20Techs-2196F3)](#tecnologias-utilizadas) | [![6. Instalação](https://img.shields.io/badge/6%20-%20Instalação-009688)](#instalacao) | [![10. Créditos](https://img.shields.io/badge/10%20-%20Créditos-607D8B)](#creditos) |
| [![3. Acessar](https://img.shields.io/badge/3%20-%20Acessar-FF9800)](#como-acessar) | [![7. Contribuir](https://img.shields.io/badge/7%20-%20Contribuir-3F51B5)](#como-contribuir) | [![11. Licença](https://img.shields.io/badge/11%20-%20Licença-E91E63)](#licenca) |
| [![4. Funções](https://img.shields.io/badge/4%20-%20Funções-9C27B0)](#funcionalidades) | [![8. FAQ](https://img.shields.io/badge/8%20-%20FAQ-FFC107)](#faq) | [![12. Perfil](https://img.shields.io/badge/12%20-%20Perfil-212121)](#perfil-do-github) |

---

<h2 id="tecnologias-utilizadas">2. ⚙ Tecnologias Utilizadas</h2>

| Camada | Tecnologias | Descrição |
| :----- | :---------- | :-------- |
| **Linguagem** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)| Linguagem principal do projeto. |
| **Front-end** | ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)| Interface web do Ticket Oracle. |
| **IA** | ![Gemini](https://img.shields.io/badge/Google%20Gemini-4285F4?style=flat-square&logo=google&logoColor=white)| Modelo que classifica e analisa os tickets. |
| **HTTP** | ![Requests](https://img.shields.io/badge/Requests-2CA5E0?style=flat-square&logo=python&logoColor=white)| Requisições HTTP. |
| **Config** | ![Dotenv](https://img.shields.io/badge/Dotenv-ECD53F?style=flat-square&logo=dotenv&logoColor=black)| Variáveis de ambiente, como a chave da API. |
| **Hosting** | ![Render](https://img.shields.io/badge/Render-46E3B7?style=flat-square&logo=render&logoColor=black)| Hospedagem da aplicação Streamlit. |

---

<h2 id="como-acessar">3. 🚀 Como Acessar</h2>

Clique no botão abaixo para abrir o Ticket Oracle online:

<div align="left">
  <a href="https://ticket-oracle-ai-python.onrender.com" target="_blank">
    <img src="src/assets/images/botão.webp" height="70" alt="Botão Acessar" />
  </a>
</div>

---

<h2 id="funcionalidades">4. 🧩 Funcionalidades Principais</h2>

| Funcionalidade | Descrição |
| :------------- | :-------- |
| 🧾 **Analisar Ticket** | Cola o texto do ticket e recebe decisão, urgência e resposta sugerida. |
| ❓ **Decisão PEDIR_INFO** | Quando falta informação, o Oráculo pede os campos que faltam em vez de inventar resposta. |
| 🐾 **Modo Capivara** | Modo leve para testes e perguntas fora do padrão de ticket. |
| 📊 **Histórico da Sessão** | Lista as análises feitas na sessão atual. |
| 📋 **Copiar Resposta** | Copia a resposta sugerida para usar no atendimento. |

---

<h2 id="destaques-tecnicos">5. 💻 Destaques Técnicos</h2>

<h3> 🔗 Front e IA no mesmo app Streamlit:</h3>

A interface em `src/app/frontend.py` chama a análise com Gemini e exibe decisão, urgência, campos faltantes e resposta sugerida sem sair da mesma tela.

<h3> ⚙ Deploy no Render com Python travado</h3>

O deploy usa Python `3.11.0` via variável de ambiente `PYTHON_VERSION` no Render, para o `pyarrow` do Streamlit instalar com wheel pronta:

```bash
PYTHON_VERSION=3.11.0
```

---

<h2 id="instalacao">6. 🚀 Instalação e Configuração Local</h2>

<h4> Clonar o Repositório:</h4>
```bash
git clone https://github.com/Domisnnet/Ticket-Oracle-AI-Python.git
```

# Acessar a pasta
```bash
cd Ticket-Oracle-AI-Python
```
# Criar e ativar o ambiente virtual
```bash
python -m venv .venv
.venv\Scripts\activate
```

# Instalar as dependências
```bash
pip install -r requirements.txt
```

# Rodar a aplicação
```bash
streamlit run src/app/frontend.py
```

Crie um arquivo `.env` na raiz com:

```bash
GOOGLE_API_KEY=sua_chave_aqui
```

---

<h2 id="como-contribuir">7. 🤝 Como Contribuir</h2>

Siga os passos abaixo para sugerir melhorias:

|  Fase  | Ação | Link / Comando |
| :----: | :--- | :------------- |
| **01** | **Fork** | [![Fork](https://img.shields.io/badge/-Fazer%20Fork-blue?style=flat-square&logo=github)](https://github.com/Domisnnet/Ticket-Oracle-AI-Python/fork) |
| **02** | **Branch** | `git checkout -b feature/MinhaMelhoria`           |
| **03** | **Commit** | `git commit -m 'feat: add nova funcionalidade'`                                                          |
| **04** | **Push**   | `git push origin feature/MinhaMelhoria`                                                            |
| **05** | **PR**     | [![Abrir PR](https://img.shields.io/badge/-Abrir%20PR-green?style=flat-square&logo=git)](https://github.com/Domisnnet/Ticket-Oracle-AI-Python/compare) |

### 🐛 Encontrou um problema?

[![Issues Abertas](https://img.shields.io/github/issues/Domisnnet/Ticket-Oracle-AI-Python?style=flat-square&color=red&logo=github)](https://github.com/Domisnnet/Ticket-Oracle-AI-Python/issues)
[![Report Bug](https://img.shields.io/badge/Reportar-Erro-critical?style=flat-square&logo=github)](https://github.com/Domisnnet/Ticket-Oracle-AI-Python/issues/new)

---

<h2 id="faq">8. 🧠 Perguntas Frequentes</h2>

<details>
<summary><strong>Por que a primeira abertura demora? ❓</strong></summary>
<p>⏳ <strong>Resposta:</strong> A aplicação está no plano gratuito do Render, que dorme após um período sem uso. A primeira requisição acorda o serviço e pode levar cerca de 50 segundos. Depois disso, fica rápido.</p>
</details>

<details>
<summary><strong>Por que o deploy falhou com erro no pyarrow? ❓</strong></summary>
<p>🐍 <strong>Resposta:</strong> O Render pode usar um Python novo demais, sem wheel pronta para o <code>pyarrow</code>. Trave a variável <code>PYTHON_VERSION=3.11.0</code> no Render e faça <code>Clear build cache & deploy</code>.</p>
</details>

<details>
<summary><strong>Onde coloco a chave da API? ❓</strong></summary>
<p>🔑 <strong>Resposta:</strong> No arquivo <code>.env</code> local como <code>GOOGLE_API_KEY</code> e no Render em <code>Settings &gt; Environment Variables</code> com o mesmo nome.</p>
</details>

<details>
<summary><strong>Posso utilizar este projeto como base para o meu portfólio? ❓</strong></summary>
<p>🤝 <strong>Resposta:</strong> Com certeza! O projeto é <strong>Open Source</strong> sob a <strong>Licença MIT</strong>. Sinta-se livre para clonar, estudar e adaptar — apenas lembre-se de dar os devidos créditos ao autor original.</p>
</details>

---

<h2 id="codigo-fonte">9. 💻 Código Fonte</h2>

Explore o projeto completo no repositório oficial:

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)
[![Repositório](https://img.shields.io/badge/Repositório-Domisnnet%2FTicket--Oracle--AI--Python-E91E63?style=for-the-badge&logo=github&labelColor=0d1117)](https://github.com/Domisnnet/Ticket-Oracle-AI-Python)

---

<h2 id="creditos">10. 📝 Créditos & Reconhecimentos</h2>

| Atribuição | Responsável / Recurso | Descrição |
| :--------- | :-------------------- | :---------- |
| **Python Dev** | **DomisDev** | Design, front-end Streamlit, integração com Gemini e configuração de deploy. |
| **IA**  | **Google Gemini** | Classificação e análise dos tickets. |
| **Hosting**   | **Render** | Hospedagem da aplicação Streamlit. |

---

<h2 id="licenca">11. 📄 Licença</h2>

Este projeto está sob a [![Licença MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://github.com/Domisnnet/Ticket-Oracle-AI-Python/blob/main/LICENSE)

---

<h2 id="perfil-do-github">12. 👨💻 Perfil do GitHub</h2>

<a href="https://github.com/Domisnnet">
  <img src="src/assets/images/DomisDev.png" width="90" alt="Acessar perfil GitHub" >
</a>

&nbsp;
<p align="center">
  <a href="#sobre-o-projeto">
    <img src=
      "https://img.shields.io/badge/⬆%20VOLTAR%20AO%20TOPO-26FF00?style=flat&labelColor=111827&color=0A0F1C" alt="Voltar ao topo" style="height: 30px;"
    >
  </a>
</p>
