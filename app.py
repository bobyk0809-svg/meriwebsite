from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = "my-secret-key"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    if username == "Boby" and password == "1234":
        session["username"] = username
        return render_template("dashboard.html", username=username)
    else:
        return "Wrong Username or Password."


@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return render_template("index.html")

    return render_template(
        "dashboard.html",
        username=session["username"]
    )


@app.route("/profile")
def profile():
    if "username" not in session:
        return render_template("index.html")

    return render_template(
        "profile.html",
        username=session["username"]
    )


@app.route("/settings")
def settings():
    if "username" not in session:
        return render_template("index.html")

    return render_template(
        "settings.html",
        username=session["username"]
    )


@app.route("/analytics")
def analytics():
    if "username" not in session:
        return render_template("index.html")

    return render_template(
        "analytics.html",
        username=session["username"]
    )


@app.route("/logout")
def logout():
    session.clear()
    return render_template("index.html")


app.run(host="0.0.0.0", port=5000, debug=True)