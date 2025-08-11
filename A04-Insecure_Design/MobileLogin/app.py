from flask import Flask, render_template, request, redirect, session, flash
import random

app = Flask(__name__)
app.secret_key = 'otp-secret-key'

otp_store = {}

@app.route('/')
def home():
    return redirect('/mobile-login')

@app.route('/mobile-login', methods=['GET', 'POST'])
def mobile_login():
    if request.method == 'POST':
        phone = request.form['phone']
        otp = str(random.randint(0000, 0350))  # 4-digit OTP
        otp_store[phone] = otp
        session['phone'] = phone
        print(f"[OTP SENT] Phone: {phone} | OTP: {otp}")
        return redirect('/verify')
    return render_template('login.html')

@app.route('/verify', methods=['GET', 'POST'])
def verify():
    phone = session.get('phone')
    if not phone:
        return redirect('/mobile-login')

    if request.method == 'POST':
        entered_otp = request.form['otp']
        real_otp = otp_store.get(phone)

        if entered_otp == real_otp:
            session['logged_in'] = True
            return redirect('/success')
        else:
            flash('OTP salah!', 'danger')

    return render_template('verify.html', phone=phone)

@app.route('/success')
def success():
    if not session.get('logged_in'):
        return redirect('/mobile-login')
    return render_template('success.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
