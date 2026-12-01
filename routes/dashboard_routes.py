
from flask import Blueprint, redirect, render_template, flash, url_for, request, session
from models.dashboard_model import get_all_contacts, delete_contact, update_contact, add_contact, verify_admin
from functools import wraps


dashboard_bp = Blueprint("dashboard", __name__)


# Login Required Decorator
def login_required(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        if "admin_id" not in session:
            flash("Please login to access the dashboard.", "warning")
            return redirect(url_for("dashboard.login"))

        return func(*args, **kwargs)

    return wrapper




# Display Contact Data
@dashboard_bp.route("/dashboard")
@login_required
def dashboard():
    contacts = get_all_contacts()

    return render_template(
        "pages/dashboard.html",
        contacts=contacts
    )



# Submit contact form
@dashboard_bp.route("/contact", methods=["POST"])
def submit_contact():

    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    contact_id = add_contact(name, email, message)

    if contact_id:
        flash("Your message has been submitted successfully.", "success")
    else:
        flash("Something went wrong. Please try again.", "error")

    return redirect(url_for("contact"))




# Delete contact
@dashboard_bp.route("/delete-contact/<int:contact_id>", methods=["POST"])
def delete_contact_record(contact_id):

    deleted_rows = delete_contact(contact_id)

    if deleted_rows:
        flash("Contact deleted successfully.", "success")
    else:
        flash("Contact record not found.", "error")

    return redirect(url_for("dashboard.dashboard"))




# Update contact
@dashboard_bp.route("/update-contact/<int:contact_id>", methods=["POST"])
def update_contact_record(contact_id):

    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    updated_rows = update_contact(
        contact_id,
        name,
        email,
        message
    )

    if updated_rows:
        flash("Contact updated successfully.", "success")
    else:
        flash("Contact was not found or no changes were made.", "info")

    return redirect(url_for("dashboard.dashboard"))





# Admin Login
@dashboard_bp.route("/login", methods=["GET", "POST"])
def login():


     # If admin is already logged in, go to dashboard
    if "admin_id" in session:
        flash("You are already logged in.", "success")
        return redirect(url_for("dashboard.dashboard"))

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        admin = verify_admin(email, password)

        if admin:

            session["admin_id"] = admin["id"]
            session["admin_email"] = admin["email"]


            return redirect(url_for("dashboard.dashboard"))

        else:

            flash("Invalid email or password.", "error")

    return render_template("pages/login.html")






# Admin Logout
@dashboard_bp.route("/logout", methods=["POST"])
@login_required
def logout():

    session.clear()

    flash("You have been logged out successfully.", "success")

    return redirect(url_for("dashboard.login"))