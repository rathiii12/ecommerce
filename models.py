from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


# User Table
class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(100), unique=True, nullable=False)

    phone = db.Column(db.String(15))

    password = db.Column(db.String(100), nullable=False)

    role = db.Column(db.String(20))
    


# Request Table
class Request(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(db.Integer)

    item_name = db.Column(db.String(100))

    category = db.Column(db.String(50))

    description = db.Column(db.Text)

    location = db.Column(db.String(100))

    reward = db.Column(db.Integer)

    status = db.Column(db.String(20), default="Pending")



# Feedback Table
class Feedback(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer)

    rating = db.Column(db.Integer)

    comment = db.Column(db.Text)