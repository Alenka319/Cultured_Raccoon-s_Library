"""Flask-приложение «Библиотека Культурного Енота»."""
from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, abort,
)

import data

app = Flask(
    __name__,
    template_folder="public",           # HTML лежат в public/
    static_folder="public/static",      # CSS в public/static/
)
app.secret_key = "raccoon_library_secret"


#  READ: главная со списком + поиск  
@app.route("/")
def index():
    q = request.args.get("search", "").strip().lower()
    all_books = data.get_all_books()

    if q:
        filtered = [
            b for b in all_books
            if q in b["title"].lower() or q in b["author"].lower()
        ]
    else:
        filtered = all_books

    recommendations = data.get_random_books(3)
    return render_template(
        "index.html",
        books=filtered,
        search_query=q,
        recommendations=recommendations,
    )


# READ: страница одной книги + отзывы 
@app.route("/book/<int:book_id>")
def book_detail(book_id):
    book = data.get_book(book_id)
    if not book:
        abort(404)

    avg_rating = None
    if book["reviews"]:
        avg_rating = round(
            sum(r["rating"] for r in book["reviews"]) / len(book["reviews"]), 1
        )

    recommendations = data.get_recommendations(book)
    return render_template(
        "book.html",
        book=book,
        avg_rating=avg_rating,
        recommendations=recommendations,
    )


#  CREATE: добавление книги 
@app.route("/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        genre = request.form.get("genre", "").strip()
        description = request.form.get("description", "").strip()
        content = request.form.get("content", "").strip()
        year = request.form.get("year", type=int) or 0

        if not title or not author:
            flash("Название и автор обязательны 🦝")
            return redirect(url_for("add_book"))

        data.add_book(title, author, year, genre, description, content)
        flash("Книга добавлена в библиотеку!")
        return redirect(url_for("index"))

    return render_template("add.html")


# UPDATE: редактирование книги 
@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit_book(book_id):
    book = data.get_book(book_id)
    if not book:
        abort(404)

    if request.method == "POST":
        data.update_book(
            book_id,
            title=request.form.get("title", "").strip() or book["title"],
            author=request.form.get("author", "").strip() or book["author"],
            year=request.form.get("year", type=int) or book["year"],
            genre=request.form.get("genre", "").strip(),
            description=request.form.get("description", "").strip(),
            content=request.form.get("content", "").strip(),
        )
        flash("Информация о книге обновлена!")
        return redirect(url_for("book_detail", book_id=book_id))

    return render_template("edit.html", book=book)


#  DELETE: удаление книги 
@app.route("/delete/<int:book_id>", methods=["POST"])
def delete_book(book_id):
    if data.delete_book(book_id):
        flash("Книга удалена из библиотеки")
    else:
        flash("Книга не найдена")
    return redirect(url_for("index"))


# CREATE: отзыв  
@app.route("/book/<int:book_id>/review", methods=["POST"])
def add_review(book_id):
    book = data.get_book(book_id)
    if not book:
        abort(404)

    author = request.form.get("author", "").strip() or "Аноним"
    text = request.form.get("text", "").strip()
    try:
        rating = float(request.form.get("rating", 0))
    except ValueError:
        rating = 0.0
    rating = max(0.0, min(10.0, rating))

    if not text:
        flash("Отзыв не может быть пустым")
        return redirect(url_for("book_detail", book_id=book_id))

    data.add_review(book_id, author, text, rating)
    flash("Спасибо за отзыв! 🦝")
    return redirect(url_for("book_detail", book_id=book_id))


# DELETE: отзыв 
@app.route("/book/<int:book_id>/review/<int:review_index>/delete", methods=["POST"])
def delete_review(book_id, review_index):
    if data.delete_review(book_id, review_index):
        flash("Отзыв удалён")
    return redirect(url_for("book_detail", book_id=book_id))

#РАЗДЕЛ АВТОРОВ
@app.route("/authors")
def authors_list():
    authors = data.get_all_authors()
    return render_template("authors.html", authors=authors)

@app.route("/author/<path:author_name>")
def author_books(author_name):
    books = data.get_books_by_author(author_name)
    if not books:
        abort(404)
    return render_template("author_detail.html", author_name=author_name, books=books)

#РАЗДЕЛ СТИХОВ
@app.route("/poems")
def poems_list():
    poems = data.get_all_poems()
    return render_template("poems.html", books=poems)

if __name__ == "__main__":
    app.run(debug=True, port=5002)