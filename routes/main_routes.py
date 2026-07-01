from flask import Blueprint, current_app, render_template


main_bp = Blueprint("main", __name__)


@main_bp.get("/")
def home():
    return render_template("home.html", app_name=current_app.config["APP_NAME"])
