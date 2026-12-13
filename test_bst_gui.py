
from penyimpanan import muat_data
from struktur_data.bst import BST

# 1. Memuat data paket dari penyimpanan aplikasi
data = muat_data()
daftar_paket = data.get("paket", [])

# 2. Membuat BST baru untuk pengujian
pohon = BST()

print("===== PENGUJIAN BST LOGIMANAGE =====")

# 3. INSERT
print("\n1. HASIL INSERT DATA")
for paket in daftar_paket:
    berhasil = pohon.insert(paket["id"], paket)
    if berhasil:
        print("Berhasil memasukkan:", paket["id"])

print("Jumlah data dalam BST:", pohon.ukuran)

# 4. SEARCH
print("\n2. HASIL PENCARIAN PAKET")
if daftar_paket:
    id_cari = daftar_paket[0]["id"]
    hasil = pohon.search(id_cari)

    if hasil is not None:
        print("ID Paket:", id_cari)
        print("Identitas Paket:", hasil)
        print("Langkah Pencarian BST:", pohon.langkah_terakhir)
    else:
        print("Paket tidak ditemukan.")

# 5. TRAVERSAL
print("\n3. HASIL TRAVERSAL BST")
print("Preorder :", pohon.preorder())
print("Inorder  :", pohon.inorder())
print("Postorder:", pohon.postorder())

# 6. DELETE PADA BST PENGUJIAN
print("\n4. HASIL PENGHAPUSAN DATA")
if daftar_paket:
    id_hapus = daftar_paket[0]["id"]
    berhasil_hapus = pohon.delete(id_hapus)

    if berhasil_hapus:
        print("Berhasil menghapus:", id_hapus)
    else:
        print("Data gagal dihapus.")

    print("Jumlah data setelah penghapusan:", pohon.ukuran)
    print("Pencarian setelah dihapus:", pohon.search(id_hapus))
else:
    print("Tidak ada data paket untuk dihapus.")

print("\n===== PENGUJIAN SELESAI =====")
