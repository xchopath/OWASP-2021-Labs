from flask import Flask, request, render_template, redirect, make_response
import jwt
import time

app = Flask(__name__)
SECRET = 'secret'  # Weak secret for demonstration

users = {
    "boss": {"password": "boss123"}
}

messages = [
    {"username": "boss", "message": "Halo semuanya!"}
]

users['diana'] = {"password": '1234567890'}

messages.append({"username": "diana", "message": "Halo Pak Boss! Apa kabar? Bapak sehat?"})

def generate_jwt(username):
    payload = {"username": username, "iat": int(time.time())}
    token = jwt.encode(payload, SECRET, algorithm="HS256")
    return token

def decode_jwt(token):
    try:
        return jwt.decode(token, SECRET, algorithms=["HS256"])
    except Exception:
        return None

@app.route('/')
def index():
    token = request.cookies.get("token")
    if token:
        data = decode_jwt(token)
        if data:
            return redirect('/chat')
    return redirect('/login')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users:
            return "User already exists"
        users[username] = {"password": password}
        return redirect('/login')
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and users[username]['password'] == password:
            resp = make_response(redirect('/chat'))
            resp.set_cookie("token", generate_jwt(username))
            return resp
        return "Invalid credentials"
    return render_template('login.html')

@app.route('/chat', methods=['GET', 'POST'])
def chat():
    token = request.cookies.get("token")
    user = decode_jwt(token) if token else None
    if not user:
        return redirect('/login')
    
    if request.method == 'POST':
        message = request.form['message']
        messages.append({"username": user['username'], "message": message})
    print(users)
    print(messages)
    return render_template('chat.html', messages=messages, username=user['username'])

@app.route('/logout')
def logout():
    resp = make_response(redirect('/login'))
    resp.set_cookie("token", '', expires=0)
    return resp

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
