Deskripsi Sistem
Sistem Antrean Rumah sakit, dibuat dengan dua struktur data utama yaitu:

HashMap: Berfungsi sebagai database lokal gunanya untuk menyimpan data pasien dengan ID sebagai kunci (key). Saat kita mencari pasien, sistem tidak perlu mengecek satu persatu dari awal, tapi bisa langsung ditemukan secara instan.

Queue: memastikan pasein yang datang lebih cepat bisa dilayani terlebih dahulu. Nomor antrean muncul berdasarkan posisi elemen di dalam antrian.

CSV: Data disimpan dalam file "data_pasien.csv" yang akan diupdate secara otomatis setiap kali ada data pasein yang ditambahkan atau dihilangkan, sehingga data tidak akan hilang saat program ditutup.

Panduan Pengguna
1. Pilih menu 1 untuk memanggil pasien. Sistem akan otomatis menghapus data pasien tersebut.

2. Pilih menu 2 lalu masukan ID pasien (contoh: p001), maka sistem akan mencari dan menampilkan data pasien secara detail.

3. Pilih menu 3 jika ada pasien ingin mendaftar, isi dengan id, nama, keluhan, dan kategori. Sistem akan otomatis memberikan nomor antrean dan memasukan ke dalam antrian

4. pilih menu 4 untuk keluar dari aplikasi.