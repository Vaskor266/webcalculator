from flask import Flask, render_template, request
import os

app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), '../templates'))

@app.route("/", methods=["GET", "POST"])
def calculator():
    result = ""
    expression = ""
    
    if request.method == "POST":
        expression = request.form.get("expression", "")
        
        if request.form.get("action") == "clear":
            expression = ""
            result = ""

        elif request.form.get("action") == "equal":
            try:
                allowed_chars = "0123456789+-*/.()"
                if all(char in allowed_chars for char in expression):
                    result = str(eval(expression))
                else:
                    result = "Error: Invalid Input"   
            except ZeroDivisionError:
                result = "Error: Division by Zero "    
            except Exception:
                result = "Error"   
    
    return render_template("index.html", expression=expression, result=result)

@app.route("/favicon.ico")
def favicon():
    return "", 204
