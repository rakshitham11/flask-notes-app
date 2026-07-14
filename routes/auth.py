from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from extensions import db
from models import User

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)


# Create Blueprint
auth_bp = Blueprint("auth", __name__)


# Home Route
@auth_bp.route("/")
def home():
    return render_template("index.html")


# Register Route
@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        # Check if email already exists
        existing_user = User.query.filter_by(
            email=email
        ).first()

        if existing_user:
            flash("Email already exists", "danger")
            return redirect(url_for("auth.register"))

        # Hash password
        hashed_password = generate_password_hash(password)

        # Create new user
        user = User(
            username=username,
            email=email,
            password=hashed_password
        )

        # Save user
        db.session.add(user)
        db.session.commit()

        flash("Registration successful", "success")

        return redirect(url_for("auth.login"))

    return render_template("register.html")


# Login Route
@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        # Find user
        user = User.query.filter_by(
            email=email
        ).first()

        # Check password
        if user and check_password_hash(
            user.password,
            password
        ):

            session["user_id"] = user.id
            session["username"] = user.username

            flash("Login successful", "success")

            return redirect(
                url_for("notes.dashboard")
            )

        flash("Invalid email or password", "danger")

    return render_template("login.html")


# Logout Route
@auth_bp.route("/logout")
def logout():

    session.clear()

    flash("Logout successful", "info")

    return redirect(
        url_for("auth.login")
    )
