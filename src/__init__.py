from flask import Flask
from dotenv import load_dotenv
from src.extentions import db
from src.models.student import Student

from src.routes.chatbot import chatbot_bp
load_dotenv()
import os


def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("DATABASE_URL")

    app.register_blueprint(chatbot_bp, url_prefix='/api')
    db.init_app(app)


    with app.app_context():
        db.create_all()
    return app
