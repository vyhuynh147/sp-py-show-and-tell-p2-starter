from flask import Flask, render_template, request

app = Flask(__name__)

# TODO: Add a route for the index template:
@app.route("/")

def index():
    return render_template("index.html")


# TODO: Add a route for Ms. Paulino's template:
@app.route('/mspaulino')
def mspaulino():
    return render_template("mspaulino.html")

# route for vy 
@app.route('/vy')
def vy():
    return render_template("vy.html")

