from flask import Flask, request, render_template
app = Flask(__name__)

@app.route("/web/sumar", methods=["GET", "POST"])
def sumar():
    if request.method=="POST":
        a = int(request.form["n1"])
        b = int(request.form["n2"])
        suma = a + b
        return render_template("suma.html", suma = suma)
    else:
        return render_template("suma.html", suma = None)

if __name__ == "__main__":
    app.run(debug=True)