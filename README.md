# Sistema de Gerenciamento de Usuários (CRUD com SQLite)

Projeto backend estruturado com arquitetura em camadas (database, repository, services e main), focado em boas práticas de organização, separação de responsabilidades e tratamento de exceções.

O sistema permite cadastro, consulta, atualização e remoção de usuários,
com validação de CPF, email, telefone, nome e controle de unicidade no banco.


## Tecnologias

- Python 3.12.3
- SQLite
- Arquitetura em camadas
- Tratamento de exceções
- Manipulação de datas com zoneinfo


## Estrutura

...

app/
├── __init__.py
├── database.py
├── models.py
├── repository.py
├── services.py
└── main.py

tests/
└── test_user.py


## Como executar

1. Clone o repositório:
git clone ...

2. Instale dependências (se houver)

3. Execute:
python app/main.py


## Funcionalidades

- Criar usuário
- Pesquisar por usuário por CPF
- Atualizar dados por CPF
- Remover por CPF
- Validação de dados
- Conversão de timezone


## Decisões Técnicas

- O banco armazena datas em UTC para evitar inconsistências de fuso horário.
- A conversão para o horário do Brasil é feita na camada de serviço.
- A validação de regras de negócio é centralizada em services.
- Nome, email, telefone, CPF possui restrição UNIQUE no banco para garantir integridade dos dados.
- A cada opção selecionada ou ação tomada que retorne algum dado para o usuário a tela é sempre atualizada para que não haja poluição visual com o acumulo de informação na tela do usuário.


## Próximos passos

- Transformar em API com FastAPI
- Implementar autenticação
- Migrar para PostgreSQL
- Adicionar testes automatizados