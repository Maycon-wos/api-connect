# ==============================================================================
# Arquivo: app/routes/connect_routes.py
# Propósito: Mapeamento e roteamento dos endpoints da API Connect usando Blueprint.
# Guia de Estilo: PEP 8
# ==============================================================================

from flask import Blueprint

from app.controllers.connect_controller import (
    atualizar_usuario_controller,
    buscar_usuario_por_id_controller,
    criar_usuario_controller,
    deletar_usuario_controller,
    listar_usuarios_controller,
)

# Declaração do Blueprint com o prefixo '/api' para centralizar os endpoints REST
connect_bp = Blueprint("connect", __name__, url_prefix="/api")


# Rota GET /api/usuarios: Listagem geral de usuários
@connect_bp.route("/usuarios", methods=["GET"])
def rota_listar_usuarios():
    return listar_usuarios_controller()


# Rota POST /api/usuarios: Cadastro de novos usuários
@connect_bp.route("/usuarios", methods=["POST"])
def rota_criar_usuario():
    return criar_usuario_controller()


# Rota GET /api/usuarios/<id>: Busca parametrizada individual
@connect_bp.route("/usuarios/<int:usuario_id>", methods=["GET"])
def rota_buscar_usuario_por_id(usuario_id: int):
    return buscar_usuario_por_id_controller(usuario_id)


# Rota PUT /api/usuarios/<id>: Atualização completa por ID
@connect_bp.route("/usuarios/<int:usuario_id>", methods=["PUT"])
def rota_atualizar_usuario(usuario_id: int):
    return atualizar_usuario_controller(usuario_id)


# Rota DELETE /api/usuarios/<id>: Exclusão de registro por ID
@connect_bp.route("/usuarios/<int:usuario_id>", methods=["DELETE"])
def rota_deletar_usuario(usuario_id: int):
    return deletar_usuario_controller(usuario_id)
