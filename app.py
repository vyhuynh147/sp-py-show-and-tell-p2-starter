from flask import Flask, render_template, request

app = Flask(__name__)

# TODO: Add a route for the index template:
@app.route("/")
def index():
    name = request.args.get("name","")
    return render_template("index.html", name=name)


# TODO: Add a route for Ms. Paulino's template:
@app.route('/mspaulino')
def mspaulino():
    name = request.args.get("name","softball")
    return render_template("mspaulino.html", name=name)

# route for vy 
@app.route('/vy')
def vy():
    name = request.args.get("name","keychain")
    return render_template("vy.html", name=name)

