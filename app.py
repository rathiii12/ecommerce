from flask import Flask, render_template, request, session, redirect
from models import db, User, Request, Feedback


app = Flask(__name__)

# Session Secret Key
app.secret_key = "hostelhelp_secret_key"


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


        return redirect('/login')


    return render_template("register.html")




# LOGIN

@app.route('/login', methods=['GET','POST'])
def login():

    if request.method == "POST":

        email = request.form['email']
        password = request.form['password']


        user = User.query.filter_by(email=email).first()


        if user and user.password == password:


            session['user_id'] = user.id
            session['username'] = user.name
            session['role'] = user.role



            if user.role.lower() == "hosteller":

                return redirect('/student_dashboard')


            elif user.role.lower() == "day_scholar":

                return redirect('/day_scholar_dashboard')


            else:

                return "Invalid Role"



        return "Invalid Email or Password"



    return render_template("login.html")






# STUDENT DASHBOARD

@app.route('/student_dashboard')
def student_dashboard():

    if 'user_id' not in session:
        return redirect('/login')


    return render_template(
        "student_dashboard.html",
        username=session.get('username')
    )






# DAY SCHOLAR DASHBOARD

@app.route('/day_scholar_dashboard')
def day_scholar_dashboard():


    if 'user_id' not in session:
        return redirect('/login')


    requests = Request.query.all()


    return render_template(
        'day_scholar_dashboard.html',
        username=session.get('username'),
        requests=requests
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

    user = {
        "name": session.get("username"),
        "email": "student@gmail.com",
        "phone": "9876543210",
        "department": "CSE",
        "year": "2",
        "role": session.get("role"),
        "college_id": "25CSE001"
    }


    return render_template(
        "profile.html",
        user=user,
        total_requests=0,
        completed_requests=0,
        accepted_tasks=0,
        total_rewards=0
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






# LOGOUT

@app.route('/logout')
def logout():

    session.clear()

    return redirect('/login')






# CREATE DATABASE TABLES

if __name__ == "__main__":


    with app.app_context():

        db.create_all()


    app.run(debug=True)