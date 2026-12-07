from flask import Flask

# Creating an application object as an instance of class Flask imported from flask package.
app = Flask(__name__) # flask uses the location of the application passed here as a starting point when it needs to load resources such as template files.

# The application then imports the routes module.
from app import routes

# the app package is defined by the app directory and __init__.py script, and it referred to in the above statement.
# Also the routes module is imported at the bottom, not the top, to avoid circular imports.
