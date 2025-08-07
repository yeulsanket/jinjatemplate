from flask import Flask , render_template
app = Flask(__name__)
@app.route("/")
def hello_world():
    name = name 
    return render_template("injext.html")
    
app.run(debug = True)



