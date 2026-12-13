
import random
import time
import statistics
from struktur_data.array_list import ArrayListPaket
from struktur_data.bst import BST
from struktur_data.hash_table import HashTablePelanggan
from contextlib import redirect_stdout
from io import StringIO

JUMLAH_DATA = [100, 1000, 10000]
JUMLAH_PENCARIAN = 100
PENGULANGAN = 7

print("=== BENCHMARK PENCARIAN LOGIMANAGE ===")
print("Pengukuran: median waktu 100 kali pencarian")
print("Satuan: detik\n")

hasil = {
    "Array/List": [],
    "BST": [],
    "Hash Table": []
}

for n in JUMLAH_DATA:
    print(f"Menguji {n} record...")

    rng = random.Random(42)
    ids = [f"PKT{i:05d}" for i in range(n)]
    rng.shuffle(ids)

    # Menyiapkan data paket
    paket = [
        {
            "id": id_paket,
            "barang": "Barang Uji",
            "berat": "1",
            "tujuan": "Pekanbaru",
            "status": "Menunggu"
        }
        for id_paket in ids
    ]

    # ARRAY/LIST
    array = ArrayListPaket(kapasitas_awal=n)
    array.data = paket.copy()
    array.ukuran = n

    # BST
    bst = BST()
    for item in paket:
        bst.insert(item["id"], item)

    # HASH TABLE
    hash_table = HashTablePelanggan()
    with redirect_stdout(StringIO()):
        for item in paket:
            hash_table.insert(
                item["id"],
                item["barang"],
                item["tujuan"]
            )

    # Target pencarian yang sama untuk semua struktur data
    target = rng.sample(ids, JUMLAH_PENCARIAN)

    metode = {
        "Array/List": lambda key: array.cari_paket(key),
        "BST": lambda key: bst.search(key),
        "Hash Table": lambda key: hash_table.search(key)
    }

    for nama, fungsi in metode.items():
        waktu_pengujian = []

        for _ in range(PENGULANGAN):
            mulai = time.perf_counter()

            for key in target:
                fungsi(key)

            selesai = time.perf_counter()
            waktu_pengujian.append(selesai - mulai)

        waktu_median = statistics.median(waktu_pengujian)
        hasil[nama].append(waktu_median)

print("\n=== HASIL PENGUKURAN WAKTU ===")
print("Waktu untuk 100 kali pencarian (detik)")
print("-" * 65)
print(f"{'Struktur Data':<15} {'100 Data':>12} {'1.000 Data':>15} {'10.000 Data':>15}")
print("-" * 65)

for nama, waktu in hasil.items():
    print(
        f"{nama:<15} "
        f"{waktu[0]:>12.8f} "
        f"{waktu[1]:>15.8f} "
        f"{waktu[2]:>15.8f}"
    )

print("-" * 65)
print("Benchmark selesai.")
