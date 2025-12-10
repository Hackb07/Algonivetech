from flask import Flask, render_template, request
from recommender import recommend
from poster_api import get_movie_poster

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    movie_cards = []

    if request.method == "POST":
        user_movie = request.form.get("movie")
        recs = recommend(user_movie)

        for r in recs:
            poster = get_movie_poster(r)
            movie_cards.append({
                "title": r,
                "poster": poster
            })

    return render_template("index.html", movies=movie_cards)

if __name__ == "__main__":
    app.run(debug=True)
