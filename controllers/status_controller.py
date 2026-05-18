from flask_smorest import Blueprint
from flask.views import MethodView
from schemas.healthcheck import HealthCheck
from datetime import datetime

blp = Blueprint("status", "status", url_prefix="/health")

@blp.route("/")
class Status(MethodView):
    @blp.response(200, HealthCheck)
    def get(self):
        return {
            "status": "OK",
            "description": "Up and running...",
            "date": datetime.now()
        }
