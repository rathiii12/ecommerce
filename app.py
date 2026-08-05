from flask import Flask, render_template, request
from models import db, User, Request, Feedback


app = Flask(__name__)


# DATABASE CONFIG

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hostelhelp.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)



# HOME

@app.route('/')
def home():
    return render_template('index.html')



# REGISTER

@app.route('/register', methods=['GET','POST'])
def register():

    if request.method == "POST":

        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        password = request.form['password']
        role = request.form['role']


        # Check existing email

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            return "Email already registered"


        new_user = User(
            name=name,
            email=email,
            phone=phone,
            password=password,
            role=role
        )


        db.session.add(new_user)
        db.session.commit()


        return render_template("login.html")


    return render_template("register.html")




# LOGIN

@app.route('/login', methods=['GET','POST'])
def login():

    if request.method == "POST":

        email = request.form['email']
        password = request.form['password']


        user = User.query.filter_by(email=email).first()


        if user and user.password == password:


            if user.role.lower() == "hosteller":

                return render_template(
                    "student_dashboard.html",
                    username=user.name
                )


            elif user.role.lower() == "day_scholar":

                return render_template(
                    "day_scholar_dashboard.html",
                    username=user.name
                )


            else:
                return "Invalid Role"



        return "Invalid Email or Password"



    return render_template("login.html")





# STUDENT DASHBOARD

@app.route('/student_dashboard')
def student_dashboard():

    return render_template(
        "student_dashboard.html",
        username="Student"
    )





# DAY SCHOLAR DASHBOARD

@app.route('/day_scholar_dashboard')
def day_scholar_dashboard():

    return render_template(
        "day_scholar_dashboard.html",
        username="Day Scholar"
    )





# CREATE REQUEST

@app.route('/create_request')
def create_request():

    return render_template(
        "create_request.html"
    )





# REQUEST LIST

@app.route('/request_list')
def request_list():

    requests = Request.query.all()

    return render_template(
        "request_list.html",
        requests=requests
    )





# REQUEST DETAILS

@app.route('/request_details/<int:id>')
def request_details(id):

    req = Request.query.get_or_404(id)

    return render_template(
        "request_details.html",
        request=req
    )





# MY REQUESTS

@app.route('/my_requests')
def my_requests():

    return render_template(
        "my_requests.html",
        requests=[]
    )





# ACCEPTED TASKS

@app.route('/accepted_tasks')
def accepted_tasks():

    return render_template(
        "accepted_tasks.html",
        tasks=[]
    )





# PROFILE

@app.route('/profile')
def profile():

    return render_template(
        "profile.html"
    )





# FEEDBACK

@app.route('/feedback')
def feedback():

    feedbacks = Feedback.query.all()

    return render_template(
        "feedback.html",
        feedbacks=feedbacks
    )





@app.route('/about')
def about():

    return render_template(
        "about.html"
    )





@app.route('/contact')
def contact():

    return render_template(
        "contact.html"
    )





# CREATE TABLES

if __name__ == "__main__":

    with app.app_context():
        db.create_all()


    app.run(debug=True)