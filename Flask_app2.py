from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return '<p>Dit is een opdracht uit les 11</p>'

if __name__ == '__main__':
    app.run(debug=True) > Flask_tryout/Flask_tryout.py

