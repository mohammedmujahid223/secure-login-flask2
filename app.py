from flask import Flask, render_template, request, redirect, url_for, session
from secure_logic import register_user, login_user, init_db

app = Flask(__name__)
app.secret_key = "secure_secret_key"  # required for sessions

# Initialize database
init_db()


@app.route("/")
def home():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        success, message = login_user(username, password)
        if success:
            session["user"] = username   # store user in session
            return redirect(url_for("dashboard"))
        else:
            error = message

    return render_template("login.html", error=error)


@app.route("/register", methods=["GET", "POST"])
def register():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        success, message = register_user(username, password)
        if success:
            return redirect(url_for("login"))
        else:
            error = message

    return render_template("register.html", error=error)


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template("dashboard.html", username=session["user"])


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
