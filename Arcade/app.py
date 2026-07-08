from flask import Flask, render_template, redirect

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/rps")
def rps():
    return redirect("http://127.0.0.1:5001")


@app.route("/tictactoe")
def tictactoe():
    return redirect("http://127.0.0.1:5002")


if __name__ == "__main__":
    app.run(port=5000, debug=True)