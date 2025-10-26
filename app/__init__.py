from flask import Flask
from .extensions import db
from .routes import register_routes

def create_app():
    print("11111111111")
    app = Flask(__name__)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///my_app_db.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    register_routes(app)

    with app.app_context():
        db.create_all()

    return app
