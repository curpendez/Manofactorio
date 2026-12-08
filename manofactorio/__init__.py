from pathlib import Path

from flask import Flask

from .rutas import web

RAIZ = Path(__file__).resolve().parent.parent


def crear_app():
    app = Flask(__name__, template_folder=str(RAIZ / "templates"),
                static_folder=str(RAIZ / "public"), static_url_path="")
    app.register_blueprint(web)
    return app
