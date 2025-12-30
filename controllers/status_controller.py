from flask_smorest import Blueprint
from flask.views import MethodView
from schemas import StatusResponse
from datetime import datetime

blp = Blueprint("status", "status", url_prefix="/status")


@blp.route("/")
class Status(MethodView):
    @blp.response(200, StatusResponse)
    def get(self):
        return {
            "status": "OK",
            "description": "Up and running...",
            "date": datetime.now()
        }
