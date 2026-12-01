
from flask import Flask, render_template
from routes.dashboard_routes import dashboard_bp
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)


# key: 5215de45572c3e33931f91bb016b457bc80be3046bdced9de26e90246a645975

app.secret_key = os.getenv("FLASK_SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("FLASK_SECRET_KEY is missing from .env file.")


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
