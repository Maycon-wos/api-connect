# ==============================================================================
# Arquivo: app.py
# Caminho: ./app.py
# Propósito: Ponto de entrada da aplicação. Instancia o servidor Flask,
#            aplica middlewares e registra os Blueprints de rotas.
# ==============================================================================

from flask import Flask, jsonify
from flask_cors import CORS

from app.routes.connect_routes import connect_bp

# Instanciação da aplicação Flask
app = Flask(__name__)

# Configuração global de CORS
CORS(app)

# Registro do Blueprint de rotas sob o prefixo /api
app.register_blueprint(connect_bp)


@app.route("/", methods=["GET"])
def health_check():
    """Endpoint básico para verificação de integridade da aplicação."""
    return jsonify(
        {"status": "sucesso", "mensagem": "API Connect inicializada e operacional."}
    ), 200


# Execução do servidor HTTP de desenvolvimento
if __name__ == "__main__":
    HOST = "0.0.0.0"
    PORTA = 5000

    print(f"[*] Servidor rodando em http://{HOST}:{PORTA}")
    app.run(host=HOST, port=PORTA, debug=True)
