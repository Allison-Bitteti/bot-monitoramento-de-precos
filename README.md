# 📊 Bot de Monitoramento de Preços
Sistema de automação desenvolvido em Python para monitoramento de preços em múltiplos marketplaces, geração de relatórios e envio automático de e-mails.

Projeto com foco em web scraping, tratamento de dados e arquitetura modular.

## 🚀 Funcionalidades

- 🔎 Busca de produtos nos sites:
    - KaBuM
    - Mercado Livre

- 🤖 Automação com Selenium
- 📁 Criação automática da base de dados
- 📊 Exportação dos dados em:
    - Excel
    - PDF

- 📧 Envio automático do relatório por e-mail
- 🗂 Organização dos arquivos em pastas do projeto

## ⚙️ Fluxo da aplicação

1. O usuário informa o nome do produto
2. O sistema cria a base de dados
3. Os scrapers acessam os marketplaces
4. Os dados são coletados e tratados com Pandas
5. O relatório é gerado em Excel e PDF
6. O e-mail é enviado automaticamente com os resultados

## 🧠 Tecnologias utilizadas
- Python
- Selenium
- Pandas
- OpenPyXL
- WebDriver Manager
- SMTP (envio de e-mail)

## 📂 Estrutura do projeto
```bash
Bot-de-Monitoramento-de-Precos/
│
├── src/
│   ├── main.py
│   │
│   ├── drivers/
│   │   └── driver.py
│   │
│   ├── scrapers/
│   │   ├── kabum.py
│   │   └── mercadoLivre.py
│   │
│   ├── utils/
│   │   ├── arquivo.py
│   │   ├── criarArquivoBase.py
│   │   └── enviarEmail.py
│   │
│   └── arquivos/
│
├── requirements.txt
└── README.md
```

## 💻 Requisitos

- Python 3.10+
- Google Chrome instalado
- Conta Gmail com senha de aplicativo

## ⚙️ Como executar o projeto
### 1️⃣ Clone o repositório
```bash
git clone https://github.com/seu-usuario/seu-repo.git
cd seu-repo
```

### 2️⃣ Crie um ambiente virtual
```bash
python -m venv nome_ambiente_env
source nome_ambiente_env/bin/activate  # Linux
venv\Scripts\activate     # Windows
```

### 3️⃣ Instale as dependências
```bash
python -m pip install -r requirements.txt
```

### 4️⃣ Configure o e-mail
No arquivo:

<code>📄 enviarEmail.py</code>

Substitua:
```python
destinatario = "email_destino@gmail.com"
remetente = "seu_email@gmail.com"
senha_app = "sua_senha_de_app"
```

⚠️ Use <b>senha de aplicativo do Gmail</b>, não sua senha normal.

### 5️⃣ Execute o projeto
```bash
python src/main.py
```

### 🖼 Exemplo de saída
O sistema irá:

✔ Criar a pasta <b>arquivos</b> automaticamente

✔ Gerar um arquivo com o nome:
```bash
precos_nome_do_produto_DD_MM_AAAA.xlsx
```

✔ Gerar o <b>PDF</b>

✔ Enviar por e-mail automaticamente

## 🎯 Objetivo do projeto
Este projeto foi desenvolvido com foco em:
- Praticar automação com Selenium
- Manipulação de dados com Pandas
- Geração de relatórios
- Envio automático de e-mails
- Organização de código em camadas

## 🔮 Melhorias futuras
- Comparativo de menor preço
- Histórico de variação de preços
- Dashboard
- Agendamento automático (cron)

## 📌 Possíveis aplicações
- Monitoramento de concorrência
- Alertas de queda de preço
- Inteligência de mercado
- Comparadores de preços

## 👨‍💻 Autor
Desenvolvido por [Allison Bitteti](https://github.com/Allison-Bitteti) 🚀