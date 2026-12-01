from flask import Flask, jsonify, request, send_from_directory


class Book:
    """Kelas dasar buku (Encapsulation: status dipinjam bersifat private)."""

    def __init__(self, book_id, title, author):
        self.id = book_id
        self.title = title
        self.author = author
        self.__available = True  # atribut private

    @property
    def available(self):
        return self.__available

    def borrow(self):
        if not self.__available:
            raise ValueError("Buku sedang dipinjam")
        self.__available = False

    def give_back(self):
        self.__available = True

    def kind(self):
        return "cetak"

    def to_dict(self):
        return {"id": self.id, "title": self.title, "author": self.author,
                "type": self.kind(), "available": self.available}


class EBook(Book):
    """Inheritance + Polymorphism: override kind() dan to_dict()."""

    def __init__(self, book_id, title, author, size_mb):
        super().__init__(book_id, title, author)
        self.size_mb = size_mb

    def kind(self):
        return "ebook"

    def to_dict(self):
        data = super().to_dict()
        data["size_mb"] = self.size_mb
        return data


class Library:
    def __init__(self):
        self.books = {}      # Dictionary sebagai struktur data
        self.next_id = 1

    def add(self, title, author, size_mb=None):
        book_id = self.next_id
        book = EBook(book_id, title, author, size_mb) if size_mb else Book(book_id, title, author)
        self.books[book_id] = book
        self.next_id += 1
        return book

    def get(self, book_id):
        return self.books.get(book_id)


app = Flask(__name__)
library = Library()
library.add("Clean Code", "Robert C. Martin")
library.add("Python Basics", "Eric Matthes", size_mb=5)


@app.route("/")
def index():
    """Halaman web sederhana yang memanggil API di bawah."""
    return send_from_directory("static", "index.html")


@app.route("/books", methods=["GET"])
def list_books():
    return jsonify([b.to_dict() for b in library.books.values()]), 200


@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    book = library.get(book_id)
    if book is None:
        return jsonify({"error": "Buku tidak ditemukan"}), 404
    return jsonify(book.to_dict()), 200


@app.route("/books", methods=["POST"])
def add_book():
    try:
        data = request.get_json(force=True)
        title = (data.get("title") or "").strip()
        author = (data.get("author") or "").strip()
        if not title or not author:
            return jsonify({"error": "title dan author wajib diisi"}), 400
        size = data.get("size_mb")
        if size is not None and not isinstance(size, (int, float)):
            return jsonify({"error": "size_mb harus angka"}), 400
        return jsonify(library.add(title, author, size).to_dict()), 201
    except Exception:
        return jsonify({"error": "Body harus JSON yang valid"}), 400


@app.route("/books/<int:book_id>/borrow", methods=["POST"])
def borrow(book_id):
    book = library.get(book_id)
    if book is None:
        return jsonify({"error": "Buku tidak ditemukan"}), 404
    try:
        book.borrow()
        return jsonify(book.to_dict()), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/books/<int:book_id>/return", methods=["POST"])
def give_back(book_id):
    book = library.get(book_id)
    if book is None:
        return jsonify({"error": "Buku tidak ditemukan"}), 404
    book.give_back()
    return jsonify(book.to_dict()), 200


@app.errorhandler(500)
def server_error(e):
    return jsonify({"error": "Kesalahan internal server"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
