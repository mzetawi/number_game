from flask import Flask, render_template, request, redirect, session
import random

app = Flask(__name__)
app.secret_key = "keep_it_secret"

@app.route("/")
def index():
 
    if "number" not in session:
        session["number"] = random.randint(1, 100)
        session["message"] = ""  
    return render_template("index.html", message=session.get("message", ""), number=session["number"])

@app.route("/guess", methods=["POST"])
def guess():
    guess = int(request.form["guess"])  
    number = session["number"]          
    if guess < number:
        session["message"] = "Too low!"
        session["color"]="red"
    elif guess > number:
        session["message"] = "Too high!"
        session["color"]="green"
    else:
        session["message"] = f"{number} was the number! 🎉"
    return redirect("/")

@app.route("/reset")
def reset():
    session.clear()   
    return redirect("/")
    
if __name__ == "__main__":
    app.run(debug=True)
