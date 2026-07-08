from flask import Flask, render_template, request, jsonify
import game

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/move", methods=["POST"])
def move():

    data = request.get_json()

    index = data["index"]

    result = game.play(index)

    return jsonify(result)


@app.route("/restart", methods=["POST"])
def restart():

    game.reset_game()

    return jsonify({
        "board": game.board,
        "status": "New Game"
    })


if __name__ == "__main__":
    app.run(port=5002, debug=True)