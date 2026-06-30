from flask import Flask, jsonify

from config import Config
from database import db


def create_app() -> Flask:
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )
    app.config.from_object(Config)

    db.init_app(app)

    @app.get("/")
    def health_check():
        return jsonify(
            {
                "app": Config.APP_NAME,
                "status": "running",
            }
        )

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host=Config.FLASK_HOST, port=Config.FLASK_PORT, debug=Config.FLASK_DEBUG)
