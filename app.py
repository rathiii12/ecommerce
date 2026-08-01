from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/student_dashboard')
def student_dashboard():
    return render_template('student_dashboard.html', username="Student")

@app.route('/day_scholar_dashboard')
def day_scholar_dashboard():
    return render_template('day_scholar_dashboard.html', username="Day Scholar")

@app.route('/create_request')
def create_request():
    return render_template('create_request.html')

@app.route('/request_list')
def request_list():
    return render_template('request_list.html', requests=[])

@app.route('/request_details/<int:id>')
def request_details(id):
    request = {
        "id": id,
        "student_name": "Demo Student",
        "title": "Need Groceries",
        "item_name": "Milk",
        "shop_name": "Reliance",
        "description": "Need 2 milk packets",
        "delivery_location": "Hostel Block A",
        "reward_amount": 50,
        "required_time": "Today",
        "status": "Pending"
    }
    return render_template("request_details.html", request=request)

@app.route('/my_requests')
def my_requests():
    return render_template("my_requests.html",
                           requests=[],
                           total_requests=0,
                           pending_requests=0,
                           accepted_requests=0,
                           completed_requests=0)

@app.route('/accepted_tasks')
def accepted_tasks():
    return render_template("accepted_tasks.html",
                           tasks=[],
                           total_tasks=0,
                           accepted_tasks=0,
                           completed_tasks=0,
                           total_rewards=0)

@app.route('/profile')
def profile():
    user = {
        "name":"Student",
        "email":"student@gmail.com",
        "phone":"9876543210",
        "department":"CSE",
        "year":"2",
        "role":"Hosteller",
        "college_id":"25CSE001"
    }
    return render_template("profile.html",
                           user=user,
                           total_requests=0,
                           completed_requests=0,
                           accepted_tasks=0,
                           total_rewards=0)

@app.route('/feedback')
def feedback():
    return render_template("feedback.html", feedbacks=[])

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/contact')
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)