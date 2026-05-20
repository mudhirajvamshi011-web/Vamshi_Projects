from flask import Flask, render_template, redirect, url_for, session  # type: ignore[reportMissingImports]

app = Flask(__name__)
app.secret_key = "secret"

@app.route('/')
def main():
    return redirect(url_for('home'))

@app.route('/index')
def home():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/signup')
def signup():
    return render_template('signup.html')

if __name__ == "__main__":
    app.run(debug=True)