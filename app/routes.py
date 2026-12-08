# The routes module handle the different URLs that the application supports.
# Handlers for the application routes are written as python functions, called view functions
#   View functions are mapped to one or more route URLs so that flask knows what logic to exectue when a client requests a given url.

# app package -> app directory having __init__.py & app is a class defined in the __init__.py file.
from flask import flash, redirect, render_template

from app import app
from app.forms import LoginForm


# A decorator modifies the function that follows it,
# it is used to register functions as callbacks for certain events.
# Below, the two decorators associate the given urls to the function.
# When a web browser requests either of these two urls, flask is going to invoke this function and pass its return value back to the browser.
@app.route("/")
@app.route("/index")
def index():
    user = {"username": "Marvin"}
    posts = [
        {"author": {"username": "John"}, "body": "Beautiful day in Noida"},
        {"author": {"username": "Susan"}, "body": "Excited for the Avengers movie!"},
    ]
    # render_template() from flask is function that takes a template filename and returns the same template but with all the placeholders in it replaced with given arguments
    # This function invokes the Jinja template engine, substituting the {{...}} blocks with given args
    return render_template("index.html", title="Home", user=user, posts=posts)


@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        flash(
            "Login requested for user {}, remember_me={}".format(
                form.username.data, form.remember_me.data
            )
        )
        return redirect("/index")
    return render_template("login.html", title="Sign In", form=form)
