from flask import Flask, render_template, request
from game import play_game

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    user_choice = None
    computer_choice = None
    result = None

    if request.method == "POST":
        user_choice = request.form["choice"]
        computer_choice, result = play_game(user_choice)

    return render_template(
        "index.html",
        user_choice=user_choice,
        computer_choice=computer_choice,
        result=result
    )

if __name__ == "__main__":
    app.run(port=5001, debug=True)