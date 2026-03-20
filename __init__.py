from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os
from flask_login import LoginManager

db = SQLAlchemy()
DB_NAME = "database.db"
# use the instance folder for the SQLite DB so user data persists across runs
DB_PATH = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'instance', DB_NAME))



def create_app():
    app=Flask(__name__)
    app.config['SECRET_KEY']= 'Kaavyasri'#encrypt the session data or cookie
    app.config['SQLALCHEMY_DATABASE_URI']=f"sqlite:///{DB_PATH}"
    db.init_app(app)
    

    from .views import views
    from .auth import auth
    app.register_blueprint(views,url_prefix='/')
    app.register_blueprint(auth,url_prefix='/')
    
   
    from .models import User,Note

    create_database(app)

    login_manager=LoginManager()
    login_manager.login_view='auth.login'
    login_manager.init_app(app)

    

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))



    return app
def create_database(app):
    # ensure the instance folder exists and create the DB file if it doesn't
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    if not os.path.exists(DB_PATH):
        with app.app_context():
            db.create_all()
        print(f'Created Database at {DB_PATH}!')