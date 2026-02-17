import os
from flask_admin import Admin
from models import db, User, People, Planet, Favorite  # <--- Importa los nuevos modelos
from flask_admin.contrib.sqla import ModelView

def setup_admin(app):
    app.secret_key = os.environ.get('FLASK_APP_KEY', 'sample key')
    app.config['FLASK_ADMIN_SWATCH'] = 'cerulean'
    admin = Admin(app, name='MY BASE DE DATES', template_mode='bootstrap3')

    # Añadimos las vistas para cada modelo
    admin.add_view(ModelView(User, db.session))
    admin.add_view(ModelView(People, db.session))   
    admin.add_view(ModelView(Planet, db.session))   
    admin.add_view(ModelView(Favorite, db.session)) 
