
Desafio ETL Santander 2026 - IA Generativa
Este projeto faz parte do desafio de ETL (Extract, Transform, Load) do Bootcamp Santander. O objetivo é extrair dados de usuários, utilizar a inteligência artificial Google Gemini para gerar mensagens de investimento personalizadas e salvar os dados processados.

🛠️ Tecnologias Utilizadas
Python 3.12+

Bibliotecas: requests, google-genai, python-dotenv

API de Origem: DummyJSON Users

IA Generativa: Google Gemini (Modelo 1.5-flash)

📋 Fluxo do Projeto (ETL)
Extract (Extração): O script consome a API dummyjson para obter uma lista de usuários com dados como nome, idade e cargo.

Transform (Transformação): * Os dados brutos são filtrados.

Cada usuário é enviado para a IA do Google Gemini.

A IA atua como um "Consultor Financeiro" e gera uma recomendação de investimento baseada no perfil do usuário.

Load (Carregamento): Os dados transformados, agora contendo a mensagem da IA, são salvos em arquivos individuais .json na pasta /users_data.

🚀 Como Executar
1. Clonar o repositório
Bash

git clone https://github.com/SanLeoAgo/santander-dev-week-2025-etl

2. Configurar as dependências
Bash
pip install requests google-genai python-dotenv

3. Configurar Variáveis de Ambiente
Crie um arquivo .env na raiz do projeto e adicione sua chave do Google AI Studio:

Plaintext

GOOGLE_API_KEY=SUA_CHAVE_AQUI
4. Executar o Script
Bash

python etl.py
📁 Estrutura de Pastas
Plaintext

├── users_data/       # Arquivos JSON gerados (após o Load)
├── etl.py            # Código principal
├── .env              # Chaves de API (não versionado)
├── .gitignore        # Arquivos ignorados pelo Git
└── README.md         # Documentação
🛡️ Segurança
Este projeto utiliza um arquivo .env para proteger a chave de API. Certifique-se de que o arquivo .env esteja listado no seu .gitignore para evitar vazamentos de credenciais.