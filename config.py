import os

basedir = os.path.abspath(os.path.dirname(__file__))
# SECRET_KEY configuration variable: is an important part in most Flask applications
# a value sourced from an environment variable is preferred, but if the environment does not define the variable, then the hardcoded string is used instead as a default.
# Flask-WTF extension uses it to protect web forms against a nasty attack called Cross-Site Request Forgery or CSRF (pronounced "seasurf")
class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'

    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or "sqlite:///" + os.path.join(basedir, 'app.db')
