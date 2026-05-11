from flask import Flask, render_template, request
from search import search

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    results = []

    if request.method == "POST":
        query = request.form.get("query")
        results = search(query)

    return render_template("index.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)