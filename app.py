from flask_smorest import Api
from flask import Flask
from controllers.status_controller import blp as status_blp

def create_app():
    app = Flask(__name__)
    app.config["API_TITLE"] = "flask-simple-todo-api"
    app.config["API_VERSION"] = "v1"
    app.config["OPENAPI_VERSION"] = "3.0.2"

    api = Api(app)

    api.register_blueprint(status_blp)
    
    return app


app = create_app()