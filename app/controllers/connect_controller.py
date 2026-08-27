# ==============================================================================
# Arquivo: app/controllers/connect_controller.py
# Propósito: Camada de controle. Processa requisições, executa validações de
#            entrada, interage com a memória e constrói respostas HTTP.
# Guia de Estilo: PEP 8
# ==============================================================================

import re

from flask import jsonify, request

from app.models.mock_data import (
    atualizar_usuario,
    buscar_indice_usuario,
    buscar_usuario_por_id,
    criar_usuario,
    deletar_usuario,
    listar_usuarios,
)


def validar_email(email: str) -> bool:
    """
    Valida a sintaxe de um endereço de e-mail utilizando Expressão Regular.

    Args:
        email (str): A string contendo o e-mail a ser validado.

    Returns:
        bool: True se o padrão for válido, False caso contrário.
    """
    padrao = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.match(padrao, email))


def listar_usuarios_controller():
    """
    Recupera todos os registros cadastrados na aplicação.

    Returns:
        tuple: (Response JSON, int Status Code 200)
    """
    usuarios = listar_usuarios()
    return jsonify({"status": "sucesso", "data": usuarios}), 200


def criar_usuario_controller():
    """
    Valida as restrições do payload para o cadastro de novos usuários.

    Returns:
        tuple: (Response JSON, int Status Code 201 Created / 400 Bad Request)
    """
    payload = request.get_json(silent=True)

    if payload is None:
        return jsonify(
            {
                "status": "erro",
                "error": "O corpo da requisição deve ser um objeto JSON válido.",
            }
        ), 400

    nome = payload.get("nome")
    email = payload.get("email")

    if not nome or not isinstance(nome, str) or not nome.strip():
        return jsonify(
            {
                "status": "erro",
                "error": "O campo 'nome' é obrigatório e deve ser um texto válido.",
            }
        ), 400

    if not email or not isinstance(email, str) or not email.strip():
        return jsonify(
            {
                "status": "erro",
                "error": "O campo 'email' é obrigatório e deve ser um texto válido.",
            }
        ), 400

    email_sanitizado = email.strip().lower()
    nome_sanitizado = nome.strip()

    if not validar_email(email_sanitizado):
        return jsonify(
            {
                "status": "erro",
                "error": "O campo 'email' fornecido possui um formato inválido.",
            }
        ), 400

    for usuario in listar_usuarios():
        if usuario["email"].lower() == email_sanitizado:
            return jsonify(
                {
                    "status": "erro",
                    "error": "O e-mail informado já está cadastrado no sistema.",
                }
            ), 400

    novo_usuario = criar_usuario(nome=nome_sanitizado, email=email_sanitizado)

    return jsonify(
        {
            "status": "sucesso",
            "message": "Usuário cadastrado com sucesso.",
            "data": novo_usuario,
        }
    ), 201


def buscar_usuario_por_id_controller(usuario_id: int):
    """
    Recupera um usuário específico via parâmetro de rota.

    Args:
        usuario_id (int): O identificador vindo da URL.

    Returns:
        tuple: (Response JSON, int Status Code 200 OK / 404 Not Found)
    """
    usuario = buscar_usuario_por_id(usuario_id)

    if usuario is None:
        return jsonify(
            {
                "status": "erro",
                "error": f"Usuário com ID {usuario_id} não foi encontrado no sistema.",
            }
        ), 404

    return jsonify({"status": "sucesso", "data": usuario}), 200


def atualizar_usuario_controller(usuario_id: int):
    """
    Edita os campos de um registro existente através do seu ID único.

    Args:
        usuario_id (int): O identificador vindo da URL.

    Returns:
        tuple: (Response JSON, int Status Code 200 / 400 / 404)
    """
    indice = buscar_indice_usuario(usuario_id)

    if indice is None:
        return jsonify(
            {
                "status": "erro",
                "error": f"Usuário com ID {usuario_id} não foi encontrado para atualização.",
            }
        ), 404

    payload = request.get_json(silent=True)

    if payload is None:
        return jsonify(
            {
                "status": "erro",
                "error": "O corpo da requisição deve ser um objeto JSON válido.",
            }
        ), 400

    nome = payload.get("nome")
    email = payload.get("email")

    if not nome or not isinstance(nome, str) or not nome.strip():
        return jsonify(
            {
                "status": "erro",
                "error": "O campo 'nome' é obrigatório para atualização.",
            }
        ), 400

    if not email or not isinstance(email, str) or not email.strip():
        return jsonify(
            {
                "status": "erro",
                "error": "O campo 'email' é obrigatório para atualização.",
            }
        ), 400

    email_sanitizado = email.strip().lower()
    nome_sanitizado = nome.strip()

    if not validar_email(email_sanitizado):
        return jsonify(
            {
                "status": "erro",
                "error": "O campo 'email' fornecido possui um formato inválido.",
            }
        ), 400

    usuario_atualizado = atualizar_usuario(indice, nome_sanitizado, email_sanitizado)

    return jsonify(
        {
            "status": "sucesso",
            "message": "Usuário atualizado com sucesso.",
            "data": usuario_atualizado,
        }
    ), 200


def deletar_usuario_controller(usuario_id: int):
    """
    Remove o usuário do sistema caso o identificador seja localizado.

    Args:
        usuario_id (int): O identificador vindo da URL.

    Returns:
        tuple: (Response JSON, int Status Code 200 OK / 404 Not Found)
    """
    indice = buscar_indice_usuario(usuario_id)

    if indice is None:
        return jsonify(
            {
                "status": "erro",
                "error": f"Usuário com ID {usuario_id} não foi encontrado para exclusão.",
            }
        ), 404

    deletar_usuario(indice)

    return jsonify(
        {
            "status": "sucesso",
            "message": f"Usuário com ID {usuario_id} foi removido com sucesso.",
        }
    ), 200
