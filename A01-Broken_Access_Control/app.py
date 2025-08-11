from flask import Flask, render_template, request, redirect, url_for
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User
from config import Config
import time

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def index():
    return render_template('landing.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        if User.query.filter_by(username=request.form['username']).first():
            return "Username already taken"
        if User.query.filter_by(email=request.form['email']).first():
            return "Email already used"
        user = User(
            username=request.form['username'],
            email=request.form['email'],
            password=request.form['password'],
            role='user'
        )
        db.session.add(user)
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username'], password=request.form['password']).first()
        if user:
            login_user(user)
            return redirect(url_for('user_dashboard'))
        return "Invalid credentials"
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

# Broken Access: No Role Check
@app.route('/admin', defaults={'subpath': ''})
@app.route('/admin/<path:subpath>')
@login_required
def admin_dashboard(subpath):
    return render_template('admin_dashboard.html', user=current_user, subpath=subpath)

@app.route('/users/dashboard')
@login_required
def user_dashboard():
    return render_template('user_dashboard.html', user=current_user)

# IDOR: No Ownership Check
@app.route('/users/profile/<int:user_id>')
@login_required
def user_profile(user_id):
    user = User.query.get_or_404(user_id)
    return render_template('profile.html', user=user)

def create_tables():
    for _ in range(10):
        try:
            db.create_all()
            if not User.query.filter_by(username='superuser').first():
                db.session.add(User(username='superuser', email='admin@company.co.id', password='P@ssw0rd', role='admin'))
                db.session.add(User(username='frengki', email='hrd@company.co.id', password='satu23456', role='HRD'))
                db.session.commit()
            break
        except OperationalError:
            print("Database not ready, retrying in 3 seconds...")
            time.sleep(3)

if __name__ == '__main__':
    with app.app_context():
        import time
        time.sleep(2)
        create_tables()
    app.run(host='0.0.0.0', port=5000)