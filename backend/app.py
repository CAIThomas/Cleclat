from flask import Flask
from config import Config
from models import db
from flask_migrate import Migrate

# Import des blueprints
from routes.users import users_bp
from routes.apartments import apartments_bp

# Création de l'app
app = Flask(__name__)
app.config.from_object(Config)

# Initialisation de la DB et migration
db.init_app(app)
migrate = Migrate(app, db)

# Enregistrement des blueprints
app.register_blueprint(users_bp, url_prefix='/api')
app.register_blueprint(apartments_bp, url_prefix='/api')

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')
