# Kalkulator Premi Tunggal Asuransi Jiwa Berjangka (Term Life)

Proyek ini adalah simulasi sederhana perhitungan Premi Tunggal Bersih (Net Single Premium) untuk produk asuransi jiwa berjangka menggunakan Python. Program ini menghitung biaya risiko berdasarkan peluang mortalitas dan nilai waktu dari uang (time value of money).

## Fitur
- Perhitungan Akurat: Menggunakan konsep peluang hidup kumulatif untuk menentukan biaya risiko setiap tahunnya.
- Validasi Input: Memastikan usia dan durasi asuransi berada dalam cakupan data tabel mortalitas.
- Asumsi Suku Bunga: Menggunakan suku bunga teknis (i) sebesar 6% per tahun untuk menghitung nilai kini (present value).

## Logika Aktuaria
Program ini mengikuti alur perhitungan sebagai berikut:
1. Faktor Diskonto(v): Menghitung nilai uang di masa depan ke masa sekarang.
2. Peluang Hidup Kumulatif : Menghitung kemungkinan nasabah bertahan hidup dari awal kontrak hingga tahun berjalan.
3. Biaya Risiko atau premi : Perkalian antara Uang Pertanggungan, faktor bunga, peluang kumulatif, dan peluang kematian tahunan.

## Cara Penggunaan
1. Jalankan script `hitung_premi.py`.
2. Masukkan data berikut saat diminta:
   - Nama pemegang polis.
   - Durasi asuransi yang diinginkan (dalam tahun).
   - Nominal Uang Pertanggungan (UP).
   - Usia saat ini (saat ini tersedia untuk range 20-30 tahun).

##  Contoh Output
masukkan nama anda : Abi
berapa tahun durasi asuransi yang anda inginkan?: 3
berapa nominal uang pertanggungan yang anda inginkan?: 2000000
masukkan usia anda : 23

Total premi tunggal saudara Abi adalah Rp6815.40


## Batasan Data
- Tabel mortalitas yang digunakan saat ini hanya mencakup usia 20 hingga 30 tahun.
- Program akan memberikan peringatan jika durasi asuransi melebihi ketersediaan data pada tabel (usia + durasi > 30).


