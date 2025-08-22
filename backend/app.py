from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Needed for session management

# Configure database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///alerts.db'
db = SQLAlchemy(app)

# Models
class Alert(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    message = db.Column(db.String(200), nullable=False)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(50), nullable=False)

# Routes
@app.route('/')
def index():
    if "username" not in session:
        return redirect(url_for('login'))

    alerts = Alert.query.all()
    return render_template("dashboard.html", alerts=alerts, username=session["username"])

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username, password=password).first()
        if user:
            session["username"] = username
            return redirect(url_for('index'))
        else:
            return "Invalid username or password"
    return render_template("login.html")

@app.route('/logout')
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))

@app.route('/add', methods=['GET', 'POST'])
def add_alert():
    if "username" not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        message = request.form["message"]
        new_alert = Alert(message=message)
        db.session.add(new_alert)
        db.session.commit()
        return redirect(url_for("index"))
    return render_template("add.html")

@app.route('/delete/<int:id>')
def delete_alert(id):
    if "username" not in session:
        return redirect(url_for('login'))

    alert = Alert.query.get_or_404(id)
    db.session.delete(alert)
    db.session.commit()
    return redirect(url_for("index"))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # Ensure tables exist
    app.run(debug=True)






