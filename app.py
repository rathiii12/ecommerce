from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from functools import wraps


# =========================================================
# APP CONFIGURATION
# =========================================================

app = Flask(__name__)

app.config["SECRET_KEY"] = "hostelhelp_secret_key"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///hostelhelp_new.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# =========================================================
# USER MODEL
# =========================================================

class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    email = db.Column(
        db.String(150),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(200),
        nullable=False
    )

    role = db.Column(
        db.String(50),
        default="student"
    )

    phone = db.Column(
        db.String(20),
        default=""
    )

    department = db.Column(
        db.String(100),
        default=""
    )

    year = db.Column(
        db.String(20),
        default=""
    )

    college_id = db.Column(
        db.String(50),
        default=""
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


# =========================================================
# REQUEST MODEL
# =========================================================

class RequestModel(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(200),
        nullable=False
    )

    item_name = db.Column(
        db.String(200),
        nullable=False
    )

    shop_name = db.Column(
        db.String(200),
        default=""
    )

    description = db.Column(
        db.Text,
        default=""
    )

    delivery_location = db.Column(
        db.String(250),
        default=""
    )

    reward_amount = db.Column(
        db.Float,
        default=0
    )

    required_time = db.Column(
        db.DateTime,
        nullable=True
    )

    status = db.Column(
        db.String(30),
        default="Pending"
    )

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    accepted_by = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    @property
    def student_name(self):

        student = User.query.get(
            self.student_id
        )

        if student:
            return student.name

        return "Unknown Student"

    @property
    def location(self):

        return self.delivery_location

    @property
    def reward(self):

        return self.reward_amount

    @property
    def category(self):

        return self.item_name


# =========================================================
# FEEDBACK MODEL
# =========================================================

class Feedback(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    request_id = db.Column(
        db.Integer,
        nullable=True
    )

    student_name = db.Column(
        db.String(100),
        default=""
    )

    day_scholar_name = db.Column(
        db.String(100),
        default=""
    )

    rating = db.Column(
        db.Integer,
        default=5
    )

    comments = db.Column(
        db.Text,
        default=""
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


# =========================================================
# HELPER
# =========================================================

def login_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:

            flash("Please login first.")

            return redirect(
                url_for("login")
            )

        return function(*args, **kwargs)

    return wrapper


def current_user():

    user_id = session.get("user_id")

    if not user_id:
        return None

    return User.query.get(user_id)


# =========================================================
# HOME
# =========================================================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# =========================================================
# REGISTER
# =========================================================

@app.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        name = request.form.get(
            "name",
            ""
        ).strip()

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        phone = request.form.get(
            "phone",
            ""
        ).strip()

        department = request.form.get(
            "department",
            ""
        ).strip()

        year = request.form.get(
            "year",
            ""
        ).strip()

        role = request.form.get(
            "role",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        confirm_password = request.form.get(
            "confirm_password",
            ""
        )

        # Convert hostel student role
        if role in [
            "student",
            "hosteller",
            "hostel_student",
            "hostel student"
        ]:

            role = "hosteller"

        elif role in [
            "day_scholar",
            "dayscholar",
            "day scholar",
            "day-scholar"
        ]:

            role = "day_scholar"

        else:

            flash(
                "Please select a valid role."
            )

            return render_template(
                "register.html"
            )

        if not name or not email or not password:

            flash(
                "Please fill all required fields."
            )

            return render_template(
                "register.html"
            )

        if password != confirm_password:

            flash(
                "Passwords do not match."
            )

            return render_template(
                "register.html"
            )

        existing_user = User.query.filter_by(
            email=email
        ).first()

        if existing_user:

            flash(
                "Email already registered. Please login."
            )

            return redirect(
                url_for("login")
            )

        new_user = User(

            name=name,

            email=email,

            phone=phone,

            department=department,

            year=year,

            password=password,

            role=role,

            college_id=""
        )

        db.session.add(
            new_user
        )

        db.session.commit()

        flash(
            "Registration successful! Please login."
        )

        return redirect(
            url_for("login")
        )

    return render_template(
        "register.html"
    )


# =========================================================
# LOGIN
# =========================================================

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        selected_role = request.form.get(
            "role",
            ""
        ).strip().lower()

        if selected_role in [
            "student",
            "hosteller",
            "hostel_student",
            "hostel student"
        ]:

            selected_role = "hosteller"

        elif selected_role in [
            "day_scholar",
            "dayscholar",
            "day scholar",
            "day-scholar"
        ]:

            selected_role = "day_scholar"

        user = User.query.filter_by(
            email=email,
            password=password
        ).first()

        if not user:

            flash(
                "Invalid email or password."
            )

            return render_template(
                "login.html"
            )

        user_role = (
            user.role or "hosteller"
        ).lower().strip()

        if user_role in [
            "student",
            "hosteller",
            "hostel_student",
            "hostel student"
        ]:

            user_role = "hosteller"

        elif user_role in [
            "day_scholar",
            "dayscholar",
            "day scholar",
            "day-scholar"
        ]:

            user_role = "day_scholar"

        if selected_role:

            if selected_role != user_role:

                flash(
                    "Selected role does not match your account."
                )

                return render_template(
                    "login.html"
                )

        session["user_id"] = user.id

        session["username"] = user.name

        session["role"] = user_role

        if user_role == "day_scholar":

            return redirect(
                url_for(
                    "day_scholar_dashboard"
                )
            )

        return redirect(
            url_for(
                "student_dashboard"
            )
        )

    return render_template(
        "login.html"
    )


# =========================================================
# STUDENT DASHBOARD
# NO LOGIN REQUIRED
# =========================================================

@app.route("/student_dashboard")
def student_dashboard():

    username = session.get(
        "username",
        "Student"
    )

    # If logged in, show their requests.
    # If not logged in, show empty list.
    if "user_id" in session:

        requests = RequestModel.query.filter_by(
            student_id=session["user_id"]
        ).order_by(
            RequestModel.created_at.desc()
        ).all()

    else:

        requests = []

    return render_template(
        "student_dashboard.html",
        username=username,
        requests=requests
    )


# =========================================================
# DAY SCHOLAR DASHBOARD
# NO LOGIN REQUIRED
# =========================================================

@app.route("/day_scholar_dashboard")
def day_scholar_dashboard():

    username = session.get(
        "username",
        "Day Scholar"
    )

    requests = RequestModel.query.filter_by(
        status="Pending"
    ).order_by(
        RequestModel.created_at.desc()
    ).all()

    return render_template(
        "day_scholar_dashboard.html",
        username=username,
        requests=requests
    )


# =========================================================
# CREATE REQUEST
# LOGIN REQUIRED
# =========================================================

@app.route(
    "/create_request",
    methods=["GET", "POST"]
)
@login_required
def create_request():

    if request.method == "POST":

        title = request.form.get(
            "title",
            ""
        ).strip()

        item_name = request.form.get(
            "item_name",
            ""
        ).strip()

        shop_name = request.form.get(
            "shop_name",
            ""
        ).strip()

        description = request.form.get(
            "description",
            ""
        ).strip()

        delivery_location = request.form.get(
            "delivery_location",
            ""
        ).strip()

        reward_text = request.form.get(
            "reward_amount",
            "0"
        ).strip()

        required_time_text = request.form.get(
            "required_time",
            ""
        ).strip()

        if not title or not item_name:

            flash(
                "Please enter the request title and item name."
            )

            return render_template(
                "create_request.html"
            )

        try:

            reward_amount = float(
                reward_text or 0
            )

        except ValueError:

            reward_amount = 0

        required_time = None

        if required_time_text:

            try:

                required_time = datetime.strptime(
                    required_time_text,
                    "%Y-%m-%dT%H:%M"
                )

            except ValueError:

                flash(
                    "Please select a valid date and time."
                )

                return render_template(
                    "create_request.html"
                )

        new_request = RequestModel(

            title=title,

            item_name=item_name,

            shop_name=shop_name,

            description=description,

            delivery_location=delivery_location,

            reward_amount=reward_amount,

            required_time=required_time,

            status="Pending",

            student_id=session["user_id"]
        )

        db.session.add(
            new_request
        )

        db.session.commit()

        flash(
            "Request posted successfully!"
        )

        return redirect(
            url_for("my_requests")
        )

    return render_template(
        "create_request.html"
    )


# =========================================================
# REQUEST LIST
# =========================================================

@app.route("/request_list")
def request_list():

    requests = RequestModel.query.order_by(
        RequestModel.created_at.desc()
    ).all()

    return render_template(
        "request_list.html",
        requests=requests
    )


# =========================================================
# REQUEST DETAILS
# =========================================================

@app.route(
    "/request_details/<int:id>"
)
def request_details(id):

    req = RequestModel.query.get_or_404(
        id
    )

    return render_template(
        "request_details.html",
        request=req
    )


# =========================================================
# MY REQUESTS
# =========================================================

@app.route("/my_requests")
@login_required
def my_requests():

    requests = RequestModel.query.filter_by(
        student_id=session["user_id"]
    ).order_by(
        RequestModel.created_at.desc()
    ).all()

    return render_template(
        "my_requests.html",
        requests=requests
    )


@app.route("/my_request")
@login_required
def my_request():

    return redirect(
        url_for("my_requests")
    )


# =========================================================
# ACCEPT REQUEST
# =========================================================

@app.route(
    "/accept_request/<int:id>",
    methods=["GET", "POST"]
)
def accept_request(id):

    req = RequestModel.query.get_or_404(
        id
    )

    if req.status != "Pending":

        flash(
            "This request is already accepted."
        )

        return redirect(
            url_for("request_list")
        )

    # Login is required ONLY when actually
    # accepting the request.
    if "user_id" not in session:

        flash(
            "Please login as a Day Scholar to accept a request."
        )

        return redirect(
            url_for("login")
        )

    role = session.get(
        "role",
        ""
    ).lower()

    if role not in [
        "day_scholar",
        "dayscholar"
    ]:

        flash(
            "Only Day Scholars can accept requests."
        )

        return redirect(
            url_for("request_list")
        )

    req.status = "Accepted"

    req.accepted_by = session["user_id"]

    db.session.commit()

    flash(
        "Request accepted successfully!"
    )

    return redirect(
        url_for("accepted_tasks")
    )


# =========================================================
# ACCEPTED TASKS
# =========================================================

@app.route("/accepted_tasks")
def accepted_tasks():

    if "user_id" not in session:

        tasks = []

    else:

        tasks = RequestModel.query.filter_by(
            accepted_by=session["user_id"]
        ).order_by(
            RequestModel.created_at.desc()
        ).all()

    return render_template(
        "accepted_tasks.html",
        tasks=tasks,
        requests=tasks
    )


# =========================================================
# COMPLETE TASK
# =========================================================

@app.route(
    "/complete_task/<int:id>",
    methods=["POST"]
)
@login_required
def complete_task(id):

    task = RequestModel.query.get_or_404(
        id
    )

    if task.accepted_by != session["user_id"]:

        flash(
            "You cannot complete this task."
        )

        return redirect(
            url_for("accepted_tasks")
        )

    task.status = "Completed"

    db.session.commit()

    flash(
        "Task marked as completed!"
    )

    return redirect(
        url_for("accepted_tasks")
    )


# =========================================================
# PROFILE
# NO LOGIN REQUIRED
# =========================================================

@app.route(
    "/profile",
    methods=["GET", "POST"]
)
def profile():

    user = current_user()

    # -----------------------------------------
    # IF LOGGED IN
    # -----------------------------------------

    if user:

        if request.method == "POST":

            user.name = request.form.get(
                "name",
                user.name
            ).strip()

            user.phone = request.form.get(
                "phone",
                user.phone or ""
            ).strip()

            user.department = request.form.get(
                "department",
                user.department or ""
            ).strip()

            user.year = request.form.get(
                "year",
                user.year or ""
            ).strip()

            db.session.commit()

            session["username"] = user.name

            flash(
                "Profile updated successfully!"
            )

            return redirect(
                url_for("profile")
            )

        total_requests = RequestModel.query.filter_by(
            student_id=user.id
        ).count()

        completed_requests = RequestModel.query.filter_by(
            student_id=user.id,
            status="Completed"
        ).count()

        accepted_tasks = RequestModel.query.filter_by(
            accepted_by=user.id
        ).count()

        completed_tasks = RequestModel.query.filter_by(
            accepted_by=user.id,
            status="Completed"
        ).all()

        total_rewards = sum(
            task.reward_amount
            for task in completed_tasks
        )

        profile_user = user

    # -----------------------------------------
    # IF NOT LOGGED IN
    # -----------------------------------------

    else:

        profile_user = {
            "name": "Guest Student",
            "email": "Please Login",
            "phone": "Not Available",
            "department": "CSE",
            "year": "2",
            "role": "Guest",
            "college_id": "Not Available"
        }

        total_requests = 0

        completed_requests = 0

        accepted_tasks = 0

        total_rewards = 0

    return render_template(
        "profile.html",

        user=profile_user,

        total_requests=total_requests,

        completed_requests=completed_requests,

        accepted_tasks=accepted_tasks,

        total_rewards=total_rewards
    )


# =========================================================
# FEEDBACK
# =========================================================

@app.route(
    "/feedback",
    methods=["GET", "POST"]
)
def feedback():

    if request.method == "POST":

        request_id = request.form.get(
            "request_id",
            ""
        ).strip()

        student_name = request.form.get(
            "student_name",
            ""
        ).strip()

        day_scholar_name = request.form.get(
            "day_scholar_name",
            ""
        ).strip()

        rating_text = request.form.get(
            "rating",
            "5"
        )

        comments = request.form.get(
            "comments",
            ""
        ).strip()

        try:

            rating = int(
                rating_text
            )

        except ValueError:

            rating = 5

        rating = max(
            1,
            min(5, rating)
        )

        feedback_item = Feedback(

            request_id=(
                int(request_id)
                if request_id.isdigit()
                else None
            ),

            student_name=student_name,

            day_scholar_name=day_scholar_name,

            rating=rating,

            comments=comments
        )

        db.session.add(
            feedback_item
        )

        db.session.commit()

        flash(
            "Feedback submitted successfully!"
        )

        return redirect(
            url_for("feedback")
        )

    feedbacks = Feedback.query.order_by(
        Feedback.created_at.desc()
    ).all()

    return render_template(
        "feedback.html",
        feedbacks=feedbacks
    )


# =========================================================
# ABOUT
# =========================================================

@app.route("/about")
def about():

    return render_template(
        "about.html"
    )


# =========================================================
# CONTACT
# =========================================================

@app.route(
    "/contact",
    methods=["GET", "POST"]
)
def contact():

    if request.method == "POST":

        flash(
            "Thank you! Your message has been received."
        )

        return redirect(
            url_for("contact")
        )

    return render_template(
        "contact.html"
    )


# =========================================================
# LOGOUT
# =========================================================

@app.route("/logout")
def logout():

    session.clear()

    flash(
        "You have been logged out."
    )

    return redirect(
        url_for("login")
    )


# =========================================================
# 404
# =========================================================

@app.errorhandler(404)
def page_not_found(error):

    try:

        return render_template(
            "404.html"
        ), 404

    except Exception:

        return (
            "404 - Page Not Found",
            404
        )


# =========================================================
# RUN APP
# =========================================================

if __name__ == "__main__":

    with app.app_context():

        db.create_all()

   app.run(host="0.0.0.0", port=5000, debug=True)