from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="2007",
    database="movie_db"
)

@app.route('/')
def home():
    cursor = conn.cursor()

    query = """
    SELECT users.name, movies.title, movies.genre, ratings.rating
    FROM ratings
    JOIN users ON ratings.user_id = users.user_id
    JOIN movies ON ratings.movie_id = movies.movie_id
    """
    cursor.execute(query)
    data = cursor.fetchall()

    return render_template("index.html", data=data)


@app.route('/recommend')
def recommend():
    genre = request.args.get('genre')

    cursor = conn.cursor()

    query = """
    SELECT movies.title, ratings.rating
    FROM movies
    JOIN ratings ON movies.movie_id = ratings.movie_id
    WHERE genre = %s
    """

    cursor.execute(query, (genre,))
    results = cursor.fetchall()

    return render_template("index.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)