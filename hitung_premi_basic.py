#tabel peluang mati berdasarkan usia saja 
tabel_mortalitas = {
    "20" : 0.00111,
    "21" : 0.00115,
    "22" : 0.00119,
    "23" : 0.00123,
    "24" : 0.00128,
    "25" : 0.00133,
    "26" : 0.00139,
    "27" : 0.00146,
    "28" : 0.00153,
    "29" : 0.00161,
    "30" : 0.00170
}

name = input("masukkan nama anda : ")
durasi = int(input("berapa tahun durasi asuransi yang anda inginkan?(dalam tahun): "))
uang_pertanggungan = int(input("berapa nominal uang pertanggungan yang anda inginkan?: "))
usia = input("masukkan usia anda : ")

# cek apakah sesuai 
usia_int = int(usia)
if (usia_int + durasi > 30) :
    print("program tidak dapat dijalankan")
elif usia_int < 20 :
    print("usia terlalu muda")
else:
    if usia in tabel_mortalitas.keys():
        peluang_mati = tabel_mortalitas[usia]
        peluang_hidup = 1- peluang_mati 
    else:
        print("program tidak dapat menghitung untuk usia lebih dari 30 tahun")



    diskonto = 1/(1+0.06) # dengan asumsi i = 6%

    total_premi_tunggal = 0
    peluang_kumulatif = 1
    for i in range(durasi):
        usia_saat_ini = str(int(usia) + i)
        peluang_kumulatif = peluang_kumulatif * (1-tabel_mortalitas[usia_saat_ini])
        total_premi_tunggal += uang_pertanggungan * (diskonto **(i+1)) * peluang_kumulatif * tabel_mortalitas[usia_saat_ini] 
        
    print(f"total premi tunggal saudara {name} adalah Rp{total_premi_tunggal:.2f}")