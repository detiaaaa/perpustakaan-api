from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

from models import Library

app = Flask(__name__)
library = Library()
library.add("Laskar Pelangi", "Andrea Hirata", 2005)
library.add("Bumi Manusia", "Pramoedya Ananta Toer", 1980)


def read_json():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        raise TypeError("Body harus berupa objek JSON")
    return data


def require_text(data, field):
    value = data.get(field)
    if not isinstance(value, str) or not value.strip():
        raise TypeError(f"Field '{field}' wajib diisi dengan teks")
    return value.strip()


def error(message, status):
    return jsonify({"error": message, "status": status}), status


@app.get("/books")
def list_books():
    only_available = request.args.get("available") == "true"
    return jsonify([b.to_dict() for b in library.all(only_available)])


@app.get("/books/<int:book_id>")
def get_book(book_id):
    return jsonify(library.get(book_id).to_dict())


@app.post("/books")
def add_book():
    data = read_json()
    title = require_text(data, "title")
    author = require_text(data, "author")
    year = data.get("year")
    # type() dipakai agar true/false tidak dianggap angka
    if type(year) is not int or year < 1000 or year > 2100:
        raise TypeError("Field 'year' harus angka antara 1000 dan 2100")
    return jsonify(library.add(title, author, year).to_dict()), 201


@app.put("/books/<int:book_id>/borrow")
def borrow_book(book_id):
    book = library.get(book_id)
    book.borrow(require_text(read_json(), "name"))
    return jsonify(book.to_dict())


@app.put("/books/<int:book_id>/return")
def return_book(book_id):
    book = library.get(book_id)
    book.give_back()
    return jsonify(book.to_dict())


@app.delete("/books/<int:book_id>")
def delete_book(book_id):
    library.delete(book_id)
    return jsonify({"message": "Buku dihapus"})


# Error handling terpusat (mekanisme sejenis try-catch)
@app.errorhandler(TypeError)
def bad_request(e):
    return error(str(e), 400)


@app.errorhandler(KeyError)
def not_found(e):
    return error(e.args[0], 404)


@app.errorhandler(ValueError)
def conflict(e):
    return error(str(e), 409)


@app.errorhandler(HTTPException)
def http_error(e):
    return error(e.description, e.code)


@app.errorhandler(Exception)
def server_error(e):
    app.logger.exception(e)
    return error("Terjadi kesalahan pada server", 500)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
