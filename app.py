import os

from flask import Flask

from config import Config
from extensions import db
from models import User, Note


def create_app():

    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Secret key for session and flash
    app.config["SECRET_KEY"] = "notes-app-secret-key-12345"

    # Initialize database
    db.init_app(app)

    # Create instance folder
    os.makedirs(app.instance_path, exist_ok=True)

    # Import blueprints
    try:
        from routes.auth import auth_bp
        from routes.notes import notes_bp
        from routes.api import api_bp

    except ImportError:
        from .routes.auth import auth_bp
        from .routes.notes import notes_bp
        from .routes.api import api_bp

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(notes_bp)
    app.register_blueprint(api_bp)

    # Create database tables
    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)

