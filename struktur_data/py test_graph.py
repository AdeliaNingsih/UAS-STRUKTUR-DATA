from struktur_data.graph import GraphDistribusi

graph = GraphDistribusi()

print("=== PENGUJIAN GRAPH LOGIMANAGE ===")

print("\n1. PENAMBAHAN WILAYAH DAN JALUR")

graph.tambah_jalur("Gudang A", "Gudang B")
graph.tambah_jalur("Gudang A", "Gudang C")
graph.tambah_jalur("Gudang B", "Gudang D")
graph.tambah_jalur("Gudang C", "Gudang E")

print("Wilayah dan jalur berhasil ditambahkan.")

print("\n2. JARINGAN DISTRIBUSI")
graph.tampilkan_graph()

print("\n3. HASIL BFS")
print(graph.bfs("Gudang A"))

print("\n4. HASIL DFS")
print(graph.dfs("Gudang A"))

print("\n5. WILAYAH TIDAK DITEMUKAN")
print(graph.bfs("Gudang Z"))

print("\n=== PENGUJIAN SELESAI ===")
