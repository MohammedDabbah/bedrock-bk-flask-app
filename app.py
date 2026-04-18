from flask import Flask
from server.routes.movie_routes import movie_bp


def create_app()->Flask:
    app = Flask(
        __name__,
        template_folder="client/templates",
        static_folder="client/static"
    )

    app.register_blueprint(movie_bp)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
