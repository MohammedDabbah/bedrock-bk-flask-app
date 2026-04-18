from flask import Blueprint
from server.controllers.movie_controller import home, ask_movie_question

movie_bp = Blueprint("movie", __name__)

movie_bp.route("/", methods=["GET"])(home)
movie_bp.route("/ask", methods=["POST"])(ask_movie_question)