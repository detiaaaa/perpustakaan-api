# API Perpustakaan Mini

REST API sederhana (Python + Flask) untuk mengelola dan meminjam buku.
Data disimpan sementara di memori, sehingga kembali ke awal saat aplikasi dimulai ulang.

## Identitas
- Nama : (isi)
- NIM  : (isi)
- Kelas: (isi)
- Repositori: (isi link)
- Video: (isi link Google Drive)

## Menjalankan dengan Docker
    docker build -t perpustakaan-api .
    docker run --rm -p 5000:5000 perpustakaan-api

## Endpoint
| Method | URL | Body JSON |
|---|---|---|
| GET | /books (opsional ?available=true) | - |
| GET | /books/{id} | - |
| POST | /books | {"title": "...", "author": "...", "year": 2020} |
| PUT | /books/{id}/borrow | {"name": "..."} |
| PUT | /books/{id}/return | - |
| DELETE | /books/{id} | - |

## Kode error
400 input salah, 404 tidak ditemukan, 405 method salah, 409 status buku bentrok, 500 kesalahan server.
