from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import Config

db = SQLAlchemy()
migrate = Migrate()

def create_app(classconfig=Config):
    app = Flask(__name__)
    app.config.from_object(classconfig)

    db.init_app(app)
    migrate.init_app(app, db)

    from .api_routes import api_bp
    app.register_blueprint(api_bp)

    return app
