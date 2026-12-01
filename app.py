
from flask import Flask, render_template
from routes.dashboard_routes import dashboard_bp

app = Flask(__name__)

app.secret_key = "dev-only-change-this-secret"

# Register dashboard routes
app.register_blueprint(dashboard_bp)


# Contact page
@app.route("/contact")
def contact():
    return render_template("pages/contact.html")

@app.route("/")
def home():
    return render_template("pages/index.html")


@app.route("/about")
def about():
    return render_template("pages/about.html")


@app.route("/services")
def services():
    return render_template("pages/services.html")



if __name__ == "__main__":
    app.run(debug=True)
