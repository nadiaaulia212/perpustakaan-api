# Perpustakaan API

API sederhana (RESTful, JSON) untuk mengelola buku perpustakaan mini, dibuat dengan Python + Flask dan dijalankan di Docker.

## Identitas Mahasiswa
- Nama  : Nadia Aulia Putri
- NIM   : 2371020023
- Kelas : 7 E

## Tautan
- Repositori GitHub : https://github.com/nadiaaulia212/perpustakaan-api
- Video Tutorial ("https://drive.google.com/drive/folders/1Bl83NBpHEL2WPjQ0OyBYi1MdEWHmvyua?usp=drive_link") 

## Konsep yang Diterapkan
- Variabel, tipe data, operator, percabangan (if/else), perulangan (list comprehension)
- Function/method dan struktur data (Dictionary di kelas `Library`)
- OOP: **Encapsulation** (`__available` private + `@property`), **Inheritance** (`EBook(Book)`), **Polymorphism** (override `kind()` dan `to_dict()`)
- Error handling: try/except, validasi input, HTTP Status Code 400, 404, 500

## Tampilan Web
Buka http://localhost:5000/ untuk halaman web yang memanggil API (daftar buku, pinjam, kembalikan, tambah buku).

## Cara Menjalankan (Docker)
```bash
docker build -t perpustakaan-api .
docker run -p 5000:5000 perpustakaan-api
```
API tersedia di http://localhost:5000

## Tanpa Docker
```bash
pip install -r requirements.txt
python app.py
```

## Endpoint
| Method | Path | Keterangan |
|---|---|---|
| GET | / | Halaman web (UI) |
| GET | /books | Daftar semua buku |
| GET | /books/<id> | Detail buku (404 jika tidak ada) |
| POST | /books | Tambah buku, body JSON `{"title","author","size_mb"(opsional)}` (400 jika tidak valid) |
| POST | /books/<id>/borrow | Pinjam buku (400 jika sudah dipinjam) |
| POST | /books/<id>/return | Kembalikan buku |

## Contoh Uji
```bash
curl http://localhost:5000/books
curl http://localhost:5000/books/99
curl -X POST localhost:5000/books -H "Content-Type: application/json" -d '{"title":""}'
curl -X POST localhost:5000/books/1/borrow
curl -X POST localhost:5000/books/1/borrow
```
