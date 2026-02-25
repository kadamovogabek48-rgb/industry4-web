from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/test", methods=["GET", "POST"])
def test():
    score = None
    if request.method == "POST":
        score = 0
        if request.form.get("q1") == "iot":
            score += 1
        if request.form.get("q2") == "27001":
            score += 1
        if request.form.get("q3") == "25010":
            score += 1
    return render_template("test.html", score=score)

if __name__ == "__main__":
    app.run()
