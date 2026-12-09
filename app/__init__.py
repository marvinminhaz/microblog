# ---- HANDLES INSTANTIATING OBJECTS, LOADING CONFIGURATIONS, INITIALIZING EXTENSIONS, REGISTERING BLUEPRINTS (ROUTES), TIES EVERYTHING TOGETHER ----

from flask import Flask
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

from config import Config

# Creating an application object as an instance of class Flask imported from flask package.
app = Flask(
    __name__
)  # flask uses the location of the application passed here as a starting point when it needs to load resources such as template files.

app.config.from_object(Config)

db = SQLAlchemy(app)
migrate = Migrate(app, db)



# the app package is defined by the app directory and __init__.py script, and it referred to in the above statement.
# Also the routes module is imported at the bottom, not the top, to avoid circular imports.

login = LoginManager(app)
login.login_view = "login"


# The application then imports the routes module.
from app import models, routes
