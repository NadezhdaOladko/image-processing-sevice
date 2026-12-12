from flask import Flask

from app.routes.images import images_bp


def create_app(test_config: dict | None = None) -> Flask:
    app = Flask(__name__)
    app.config.from_object('config')

    if test_config is not None:
        app.config.update(test_config)

    app.register_blueprint(images_bp)

    return app