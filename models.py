from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Enum as SAEnum

db = SQLAlchemy()

# Status choices (used by model & UI)
STATUS_CHOICES = ('applied', 'shortlisted', 'rejected')

# PostgreSQL enum type will be created via migrations
status_enum = SAEnum(*STATUS_CHOICES, name="application_status")

class Application(db.Model):
    __tablename__ = "applications"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), nullable=False, index=True)
    job_title = db.Column(db.String(200), nullable=False)
    status = db.Column(status_enum, nullable=False, default='applied')

    def __repr__(self):
        return f"<Application {self.id} {self.name} - {self.job_title}>"
