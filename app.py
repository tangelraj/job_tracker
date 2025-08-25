from flask import Flask, render_template, request, redirect, url_for, flash
from flask_migrate import Migrate
from dotenv import load_dotenv

from config import Config
from models import db, Application, STATUS_CHOICES
from forms import ApplicationForm, DeleteForm

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate = Migrate(app, db)   # enables flask db commands

    # LIST + filter by status
    @app.route("/")
    def index():
        status = request.args.get("status")
        q = Application.query
        if status in STATUS_CHOICES:
            q = q.filter_by(status=status)
        applications = q.order_by(Application.id.desc()).all()
        delete_form = DeleteForm()
        return render_template("applications_list.html", applications=applications, current_status=status, delete_form=delete_form)

    # ADD
    @app.route("/add", methods=["GET", "POST"])
    def add_application():
        form = ApplicationForm()
        if form.validate_on_submit():
            app_obj = Application(
                name=form.name.data.strip(),
                email=form.email.data.strip().lower(),
                job_title=form.job_title.data.strip(),
                status=form.status.data
            )
            db.session.add(app_obj)
            db.session.commit()
            flash("Application added.", "success")
            return redirect(url_for("index"))
        return render_template("application_form.html", form=form, form_title="Add Application")

    # EDIT (full)
    @app.route("/edit/<int:app_id>", methods=["GET", "POST"])
    def edit_application(app_id):
        app_obj = Application.query.get_or_404(app_id)
        form = ApplicationForm(obj=app_obj)
        if form.validate_on_submit():
            app_obj.name = form.name.data.strip()
            app_obj.email = form.email.data.strip().lower()
            app_obj.job_title = form.job_title.data.strip()
            app_obj.status = form.status.data
            db.session.commit()
            flash("Application updated.", "success")
            return redirect(url_for("index"))
        return render_template("application_form.html", form=form, form_title="Edit Application")

    # QUICK status update (inline)
    @app.route("/update-status/<int:app_id>", methods=["POST"])
    def update_status(app_id):
        new_status = request.form.get("status")
        if new_status not in STATUS_CHOICES:
            flash("Invalid status.", "danger")
            return redirect(request.referrer or url_for("index"))
        app_obj = Application.query.get_or_404(app_id)
        app_obj.status = new_status
        db.session.commit()
        flash("Status updated.", "info")
        return redirect(request.referrer or url_for("index"))

    # DELETE
    @app.route("/delete/<int:app_id>", methods=["POST"])
    def delete_application(app_id):
        form = DeleteForm()
        if not form.validate_on_submit():
            flash("Invalid delete request.", "danger")
            return redirect(url_for("index"))
        app_obj = Application.query.get_or_404(app_id)
        db.session.delete(app_obj)
        db.session.commit()
        flash("Application deleted.", "warning")
        return redirect(url_for("index"))

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
