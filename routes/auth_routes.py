from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for


auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        current_app.logger.info("Login form submitted during Phase 1 setup")
        flash("Authentication module will be activated in Phase 2.", "info")
        return redirect(url_for("auth.login"))

    return render_template("login.html", app_name=current_app.config["APP_NAME"])
