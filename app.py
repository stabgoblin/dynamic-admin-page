from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'super_secret_key_change_me'  # Required for flashing messages

# Hardcoded credentials for demonstration
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'password123'

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        return "<h1>Welcome to the Admin Dashboard!</h1>"
    else:
        flash("Invalid credentials, please try again.")
        return redirect(url_for('index'))

if __name__ == '__main__':
    # host='0.0.0.0' makes the server accessible on your local network
    # port=5000 is the default Flask port
    app.run(host='0.0.0.0', port=5000, debug=True)