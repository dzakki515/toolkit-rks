# Nama  : Dzakki Agung Hermawan
# NIM   : 4332611037
# Kelas : RKS malam 1B

import hashlib
import os

PORT_BAHAYA = [21, 23, 3389]
FILE_PORTS = "ports.txt"

# Soal 1
def menu_cek_integritas():
    nama_berkas = input("Nama berkas: ").strip()
    if not os.path.exists(nama_berkas):
        print(f"Berkas '{nama_berkas}' tidak ditemukan.")
        return

    nama_baseline = f"baseline-{nama_berkas}"
    hash_sekarang = hitung_hash_berkas(nama_berkas)

    if not os.path.exists(nama_baseline):
        with open(nama_baseline, "w") as f:
            f.write(hash_sekarang)
        print(f"Baseline disimpan ke {nama_baseline}")
    else:
        with open(nama_baseline, "r") as f:
            hash_lama = f.read().strip()

        if hash_sekarang == hash_lama:
            print(f"AMAN: {nama_berkas} tidak berubah.")
        else:
            print(f"PERINGATAN: {nama_berkas} telah berubah!")


def main():
    ports = muat_ports(FILE_PORTS)

    while True:
        pilih = input("Pilih [1/2/3/0]: ").strip()

        if pilih == "1":
            menu_cek_port(ports)
        elif pilih == "2":
            menu_hash_teks()
        elif pilih == "3":
            menu_cek_integritas()
        elif pilih == "0":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak dikenal.")

# Soal 3
def muat_ports(nama_berkas):
    ports = []
    try:
        with open(nama_berkas, "r") as f:
            for baris in f:
                baris = baris.strip()
                if baris:
                    ports.append(int(baris))
    except FileNotFoundError:
        print(f"{nama_berkas} tidak ada, mulai dengan data kosong.")
    except ValueError:
        print(f"Format data di {nama_berkas} tidak valid.")
    return ports


def menu_cek_port(ports):
    if not ports:
        print("Belum ada port untuk dicek.")
        return

    for p in ports:
        if p in PORT_BAHAYA:
            print(f"Port {p}: berisiko")
        else:
            print(f"Port {p}: aman")


def menu_hash_teks():
    teks = input("Teks: ")
    hasil_hash = hashlib.sha256(teks.encode()).hexdigest()[:16]
    print("Hash:", hasil_hash)


def hitung_hash_berkas(nama_berkas):
    sha256 = hashlib.sha256()
    with open(nama_berkas, "rb") as f:
        for blok in iter(lambda: f.read(4096), b""):
            sha256.update(blok)
    return sha256.hexdigest()


if __name__ == "__main__":
    main()
# Fitur cek integritas berkas SHA-256 selesai diuji
