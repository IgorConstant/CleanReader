import os
import secrets

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

from extractor.article_extractor import ArticleExtractor

# Carregar variáveis de ambiente do arquivo .env (se existir)
load_dotenv()

app = Flask(__name__)

app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", secrets.token_hex(16))

# Configurações adicionais
app.config["JSON_AS_ASCII"] = False  # Permite caracteres especiais em JSON
app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024  # Aumenta o limite para 50 MB

extractor = ArticleExtractor()


@app.route("/")
def index():
    """Página inicial"""
    return render_template("index.html")


@app.route("/extract", methods=["POST"])
def extract():
    """Endpoint para extrair artigo"""
    try:
        data = request.get_json()
        url = data.get("url")

        if not url:
            return jsonify({"error": "URL não fornecida"}), 400

        # Extrai o conteúdo
        article_data = extractor.extract_content(url)

        if "error" in article_data:
            return jsonify(article_data), 400

        return jsonify(article_data), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/article")
def article():
    """Página de exibição do artigo"""
    return render_template("article.html")


@app.errorhandler(404)
def not_found(e):
    """Página de erro 404"""
    return render_template("index.html"), 404


@app.errorhandler(500)
def internal_error(e):
    """Página de erro 500"""
    return jsonify({"error": "Erro interno do servidor"}), 500


if __name__ == "__main__":
    debug_mode = os.getenv("FLASK_ENV") == "development"
    app.run(debug=debug_mode, host="0.0.0.0", port=2800)
