import csv
import os
from hash_map import HashMap
from queue import Queue

def simpan_ke_csv(data_pasien_obj, file_path, id_pasien_dihapus=None):
    with open(file_path, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['id', 'nama', 'keluhan', 'prioritas', 'antrian']) 
        list_antrian = antrian.items
        for id_pasien, detail in data_pasien_obj.get_all().items():
            if id_pasien != id_pasien_dihapus:
                if id_pasien in list_antrian:
                    no_antrian = list_antrian.index(id_pasien) + 1
                else:
                    no_antrian = 0

                writer.writerow([id_pasien, detail['nama'], detail['keluhan'], detail['prioritas'], no_antrian])

data_pasien = HashMap()
antrian = Queue()

base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, 'data_pasien.csv')

if os.path.exists(file_path):
    file = open(file_path, 'r', encoding='utf-8')
    reader = list(csv.reader(file))
    if len(reader) > 1:
        for row in reader[1:]:
            if len(row) >= 4:
                data_pasien.insert(row[0], {
                    'nama': row[1], 
                    'keluhan': row[2], 
                    'prioritas': row[3]
                    })
                antrian.enqueue(row[0])

file.close()

while True:
    print("\n=== MENU ANTRIAN RUMAH SAKIT ===")
    print("1. Panggil Pasien")
    print("2. Cari Data Pasien")
    print("3. Tambah Pasien Baru")
    print("4. Keluar")

    pilih = input("Pilih menu (1/2/3/4): ")

    if pilih == '1':
        id_panggilan = antrian.dequeue()
        if id_panggilan:
            pasien = data_pasien.get(id_panggilan)
            print(f"\nMEMANGGIL: {pasien['nama']} | Keluhan: {pasien['keluhan']}")

            del data_pasien.map[id_panggilan]
            simpan_ke_csv(data_pasien, file_path, id_panggilan)
            print("Pasien telah dipanggil dan dihappus dari antrian")
        else:
            print("\nAntrian habis")

    elif pilih == '2':
        id_cari = input("Masukkan ID pasien (ex: P001): ")
        hasil = data_pasien.get(id_cari)
        if hasil:
            list_antrian = antrian.items
            if id_cari in list_antrian:
                posisi = list_antrian.index(id_cari) + 1
            else:
                posisi = "sudah dipanggil"
            print(f"\nDATA DITEMUKAN: {hasil['nama']} | Keluhan: {hasil['keluhan']} | Prioritas: {hasil['prioritas']}")
        else:
            print("\nData tidak ditemukan.")
        
    elif pilih == '3':
        while True:
            id_baru = input("Masukkan ID baru (contoh: p001): ")

            if id_baru.lower() == 'batal':
                break

            if id_baru in data_pasien.get_all():
                print(f"\nError: ID {id_baru} sudah terdaftar! Gunakan ID lain.")
            else:    
                nama_baru = input("Masukkan nama: ")
                keluh_baru = input("Masukkan keluhan: ")
                prio_baru = input("Masukkan Kategori bahaya (rendah/sedang/darurat): ")
                no_antrian = len(antrian.items) + 1

                detail_baru = {
                    'nama': nama_baru, 
                    'keluhan': keluh_baru, 
                    'prioritas': prio_baru,
                    'antrian' : no_antrian
                }
                data_pasien.insert(id_baru, detail_baru)
                antrian.enqueue(id_baru)
                simpan_ke_csv(data_pasien, file_path)
                print("\nPasien berhasil ditambahkan ke antrian!")
                print(f"\nPasien berhasil ditambahkan! Nomor antrian pasien: {len(antrian.items)}")
                break

    elif pilih == '4':
        print("Menu Ditutup. Terima kasih!")
        break

    else:
        print("\nPilihan tidak ada")