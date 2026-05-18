from flask_smorest import Api
from flask import Flask
from extensions import api, db
from config import configs, EnvironmentConfig


def register_error_handlers(app):

    @app.errorhandler(400)
    def not_found_error(error):
        return {"error": "resource not found"}, 400

    @app.errorhandler(500)
    def internal_server_eror(error):
        app.logger.error(f"Internal Server Error: {error}")
        return {"error": "Internal Server Error"}, 500

def create_app(env_config=EnvironmentConfig.DEV):
    app = Flask(__name__)
    app.config.from_object(configs[env_config])

    db.init_app(app)
    api.init_app(app)

    from controllers.status_controller import blp as status_blp

    api.register_blueprint(status_blp)

    register_error_handlers(app)
    
    return app

app = create_app()