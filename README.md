# API Connect - Gerenciamento de Usuários

O **API Connect** é uma interface de programação de aplicações (API REST) desenvolvida para gerenciar o cadastro e a manipulação de dados de usuários. O projeto foi projetado utilizando a arquitetura de Separação de Responsabilidades (MVC/Layered) para garantir escalabilidade, legibilidade e fácil manutenção do código.

---

## 🚀 Tecnologias Utilizadas

- **Linguagem:** Python 3.10+
- **Framework Web:** Flask
- **Middleware:** Flask-CORS (Cross-Origin Resource Sharing)
- **Controle de Versão:** Git & GitHub

---

## 📁 Estrutura do Projeto

```text
projeto_connect/
├── app.py
├── .gitignore
├── README.md
└── app/
    ├── __init__.py
    ├── models/
    │   ├── __init__.py
    │   └── mock_data.py
    ├── controllers/
    │   ├── __init__.py
    │   └── connect_controller.py
    └── routes/
        ├── __init__.py
        └── connect_routes.py
```

---

## ⚙️ Como Executar a Aplicação Localmente

### Pré-requisitos

- Python 3 instalado no sistema.
- Gerenciador de pacotes `pip` atualizado.

### Passo a Passo

**1. Clonar o repositório:**

```bash
git clone [https://github.com/Maycon-wos/api-connect.git](https://github.com/Maycon-wos/api-connect.git)
cd api-connect
```

**2. (Opcional) Criar e ativar um ambiente virtual:**

Linux/macOS:
```bash
python3 -m venv venv
source venv/bin/activate
```

Windows (PowerShell):
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**3. Instalar as dependências:**

```bash
pip install flask flask-cors
```

**4. Iniciar o servidor da API:**

```bash
python app.py
```

A API estará operacional no endereço: `http://localhost:5000`

---

## 📌 Documentação dos Endpoints (Rotas da API)

| Método | Endpoint | Descrição | Status de Sucesso | Status de Erro |
|--------|----------|-----------|--------------------|-----------------|
| GET | `/` | Health check (Verificação de integridade) | 200 OK | - |
| GET | `/api/usuarios` | Retorna a lista completa de usuários | 200 OK | - |
| POST | `/api/usuarios` | Cadastra um novo usuário no sistema | 201 Created | 400 Bad Request |
| GET | `/api/usuarios/<id>` | Busca um usuário específico pelo ID | 200 OK | 404 Not Found |
| PUT | `/api/usuarios/<id>` | Atualiza as informações de um usuário por ID | 200 OK | 400 Bad Request, 404 Not Found |
| DELETE | `/api/usuarios/<id>` | Remove um usuário do banco de dados por ID | 200 OK | 404 Not Found |

---

## 📝 Exemplos de Requisição e Resposta

### 1. Cadastrar Usuário (`POST /api/usuarios`)

**Payload (Corpo da Requisição - JSON):**

```json
{
  "nome": "Carlos Andrade",
  "email": "carlos@exemplo.com"
}
```

**Resposta de Sucesso (201 Created):**

```json
{
  "status": "sucesso",
  "message": "Usuário cadastrado com sucesso.",
  "data": {
    "id": 3,
    "nome": "Carlos Andrade",
    "email": "carlos@exemplo.com"
  }
}
```

**Resposta de Erro de Validação (400 Bad Request):**

```json
{
  "status": "erro",
  "error": "O campo 'email' é obrigatório e deve ser um texto válido."
}
```

### 2. Buscar Usuário por ID Inexistente (`GET /api/usuarios/999`)

**Resposta de Erro (404 Not Found):**

```json
{
  "status": "erro",
  "error": "Usuário com ID 999 não foi encontrado no sistema."
}
```