# ==============================================================================
# Arquivo: app/models/mock_data.py
# Propósito: Camada de persistência em memória (Mock DB). Contém a estrutura
#            de dados e as funções puras de manipulação (CRUD).
# Guia de Estilo: PEP 8
# ==============================================================================

# Simulação de um banco de dados relacional armazenado em memória RAM
USUARIOS_DB = [
    {"id": 1, "nome": "Maycon Silva", "email": "maycon@exemplo.com"},
    {"id": 2, "nome": "Ana Costa", "email": "ana.costa@exemplo.com"},
]

# Controladora interna de ID sequencial auto-incrementado
_proximo_id = 3


def obter_proximo_id() -> int:
    """
    Incrementa e retorna a sequência numérica do próximo ID disponível.

    Returns:
        int: O identificador único para o novo registro.
    """
    global _proximo_id
    id_atual = _proximo_id
    _proximo_id += 1
    return id_atual


def listar_usuarios() -> list:
    """
    Retorna a coleção completa de usuários em memória.

    Returns:
        list: Lista de dicionários contendo todos os usuários.
    """
    return USUARIOS_DB


def buscar_usuario_por_id(usuario_id: int) -> dict | None:
    """
    Percorre a lista em memória em busca de um usuário pelo seu ID único.

    Args:
        usuario_id (int): Identificador numérico do usuário.

    Returns:
        dict | None: Dicionário do usuário se encontrado, ou None se ausente.
    """
    for usuario in USUARIOS_DB:
        if usuario["id"] == usuario_id:
            return usuario
    return None


def buscar_indice_usuario(usuario_id: int) -> int | None:
    """
    Localiza o índice posicional de um usuário dentro da lista USUARIOS_DB.

    Args:
        usuario_id (int): Identificador numérico a ser buscado.

    Returns:
        int | None: O índice numérico (0, 1, 2...) ou None caso não exista.
    """
    for indice, usuario in enumerate(USUARIOS_DB):
        if usuario["id"] == usuario_id:
            return indice
    return None


def criar_usuario(nome: str, email: str) -> dict:
    """
    Instancia e insere um novo dicionário de usuário na lista em memória.

    Args:
        nome (str): Nome do usuário já validado e formatado.
        email (str): E-mail do usuário já validado e sanitizado.

    Returns:
        dict: O objeto do usuário recém-criado com seu ID atribuído.
    """
    novo_usuario = {"id": obter_proximo_id(), "nome": nome, "email": email}
    USUARIOS_DB.append(novo_usuario)
    return novo_usuario


def atualizar_usuario(indice: int, nome: str, email: str) -> dict:
    """
    Sobrescreve as propriedades de um registro na posição indicada.

    Args:
        indice (int): A posição exata do elemento na lista USUARIOS_DB.
        nome (str): Novo nome do usuário.
        email (str): Novo e-mail do usuário.

    Returns:
        dict: O dicionário do usuário atualizado.
    """
    USUARIOS_DB[indice]["nome"] = nome
    USUARIOS_DB[indice]["email"] = email
    return USUARIOS_DB[indice]


def deletar_usuario(indice: int) -> None:
    """
    Remove o registro da lista em memória utilizando a sua posição de índice.

    Args:
        indice (int): A posição exata do registro a ser removido via pop().
    """
    USUARIOS_DB.pop(indice)
