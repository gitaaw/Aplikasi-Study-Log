catatan = []

# Daftar mata pelajaran yang tersedia
DAFTAR_MAPEL = [
    "Bahasa Indonesia",
    "Bahasa Inggris",
    "Sejarah",
    "Matematika",
    "Geografi",
    "Sosiologi",
    "Seni Budaya",
    "PPKn",
    "Bahasa Jawa",
    "Ekonomi",
    "Agama"
]

# Definisi warna ANSI
HIJAU = "\033[92m"
KUNING = "\033[93m"
BIRU = "\033[94m"
MERAH = "\033[91m"
PUTIH = "\033[97m"
RESET = "\033[0m"
BOLD = "\033[1m"

def tambah_catatan():
    print(f"\n{BIRU}{BOLD}📝 --- Tambah Catatan Belajar --- {RESET}")
    
    # Menampilkan pilihan mata pelajaran
    print(f"\n{KUNING}📚 Pilih mata pelajaran:{RESET}")
    for i, pelajaran in enumerate(DAFTAR_MAPEL, 1):
        print(f"{HIJAU}{i:2}. {pelajaran}{RESET}")
    
    # Validasi pilihan mapel
    while True:
        try:
            pilihan_mapel = int(input(f"\n{KUNING}Pilih nomor mapel (1-{len(DAFTAR_MAPEL)}): {RESET}"))
            if 1 <= pilihan_mapel <= len(DAFTAR_MAPEL):
                mapel = DAFTAR_MAPEL[pilihan_mapel - 1]
                break
            else:
                print(f"{MERAH}❌ Pilihan harus antara 1 sampai {len(DAFTAR_MAPEL)}!{RESET}")
        except ValueError:
            print(f"{MERAH}❌ Masukan tidak valid! Silakan masukkan angka.{RESET}")
    
    # Meminta input topik
    topik = input(f"{KUNING}🎯 Masukkan topik belajar: {RESET}").strip().title()
    
    # Validasi input durasi (harus angka)
    while True:
        try:
            durasi = int(input(f"{KUNING}⏱️  Masukkan durasi belajar (menit): {RESET}"))
            if durasi <= 0:
                print(f"{MERAH}❌ Durasi harus lebih dari 0 menit!{RESET}")
                continue
            break
        except ValueError:
            print(f"{MERAH}❌ Masukan tidak valid! Silakan masukkan angka.{RESET}")
    
    # Membuat dictionary untuk menyimpan catatan
    catatan_baru = {
        "mapel": mapel,
        "topik": topik,
        "durasi": durasi
    }
    
    # Menambahkan ke dalam list catatan
    catatan.append(catatan_baru)
    print(f"{HIJAU}✅ Catatan '{topik}' untuk {mapel} berhasil ditambahkan!{RESET}")

def lihat_catatan():
    print(f"\n{BIRU}{BOLD}📚 --- Daftar Catatan Belajar --- {RESET}")
    
    # Cek apakah ada catatan
    if len(catatan) == 0:
        print(f"{MERAH}⚠️  Belum ada catatan belajar. Silakan tambahkan catatan terlebih dahulu!{RESET}")
        return
    
    # Menampilkan header tabel dengan warna
    print(f"\n{BOLD}{KUNING}{'No':<5} {'📚 Mapel':<18} {'🎯 Topik':<22} {'⏱️  Durasi':<12}{RESET}")
    print(f"{KUNING}{'═' * 60}{RESET}")
    
    # Menampilkan setiap catatan
    for i, item in enumerate(catatan, 1):
        no = i
        mapel = item["mapel"]
        topik = item["topik"]
        durasi = item["durasi"]
        
        print(f"{PUTIH}{no:<5} {mapel:<18} {topik:<22} {durasi:<12}{RESET}")
    
    print(f"{KUNING}{'═' * 60}{RESET}")
    print(f"{HIJAU}📊 Total catatan: {len(catatan)}{RESET}")

def total_waktu():
    print(f"\n{BIRU}{BOLD}⏰ --- Total Waktu Belajar --- {RESET}")
    
    # Cek apakah ada catatan
    if len(catatan) == 0:
        print(f"{MERAH}⚠️  Belum ada catatan belajar. Silakan tambahkan catatan terlebih dahulu!{RESET}")
        return
    
    # Menghitung total durasi
    total_durasi = 0
    for item in catatan:
        total_durasi += item["durasi"]
    
    # Konversi ke jam dan menit
    jam = total_durasi // 60
    menit = total_durasi % 60
    
    # Menampilkan hasil dengan warna
    print(f"\n{KUNING}{'═' * 45}{RESET}")
    print(f"{HIJAU}🎯 Total waktu belajar: {total_durasi} menit{RESET}")
    print(f"{HIJAU}🕐 Atau: {jam} jam {menit} menit{RESET}")
    print(f"{HIJAU}📊 Jumlah catatan: {len(catatan)}{RESET}")
    print(f"{HIJAU}📈 Rata-rata waktu per catatan: {total_durasi // len(catatan)} menit{RESET}")
    print(f"{KUNING}{'═' * 45}{RESET}")

def filter_per_mapel():
    print(f"\n{BIRU}{BOLD}🔍 --- Filter Catatan per Mapel --- {RESET}")
    
    # Cek apakah ada catatan
    if len(catatan) == 0:
        print(f"{MERAH}⚠️  Belum ada catatan belajar. Silakan tambahkan catatan terlebih dahulu!{RESET}")
        return
    
    # Mengumpulkan daftar mapel unik
    daftar_mapel = []
    for item in catatan:
        if item["mapel"] not in daftar_mapel:
            daftar_mapel.append(item["mapel"])
    
    # Menampilkan pilihan mapel
    print(f"\n{KUNING}📚 Mapel yang tersedia:{RESET}")
    for i, mapel in enumerate(daftar_mapel, 1):
        print(f"{HIJAU}{i}. {mapel}{RESET}")
    
    # Meminta user memilih mapel
    while True:
        try:
            pilih_mapel = int(input(f"\n{KUNING}Pilih nomor mapel: {RESET}"))
            if 1 <= pilih_mapel <= len(daftar_mapel):
                mapel_terpilih = daftar_mapel[pilih_mapel - 1]
                break
            else:
                print(f"{MERAH}❌ Pilihan harus antara 1 sampai {len(daftar_mapel)}!{RESET}")
        except ValueError:
            print(f"{MERAH}❌ Masukan tidak valid! Silakan masukkan angka.{RESET}")
    
    # Filter catatan sesuai mapel yang dipilih
    catatan_filtered = [item for item in catatan if item["mapel"] == mapel_terpilih]
    
    # Menampilkan hasil filter
    print(f"\n{BIRU}{BOLD}📚 Catatan untuk Mapel: {mapel_terpilih}{RESET}")
    print(f"\n{BOLD}{KUNING}{'No':<5} {'🎯 Topik':<27} {'⏱️  Durasi':<12}{RESET}")
    print(f"{KUNING}{'═' * 50}{RESET}")
    
    for i, item in enumerate(catatan_filtered, 1):
        topik = item["topik"]
        durasi = item["durasi"]
        print(f"{PUTIH}{i:<5} {topik:<27} {durasi:<12}{RESET}")
    
    print(f"{KUNING}{'═' * 50}{RESET}")
    
    # Hitung total waktu untuk mapel tersebut
    total_durasi_mapel = sum(item["durasi"] for item in catatan_filtered)
    jam = total_durasi_mapel // 60
    menit = total_durasi_mapel % 60
    
    print(f"{HIJAU}📊 Total catatan: {len(catatan_filtered)}{RESET}")
    print(f"{HIJAU}⏰ Total waktu belajar: {total_durasi_mapel} menit ({jam}j {menit}m){RESET}")

def cari_catatan():
    print(f"\n{BIRU}{BOLD}🔍 --- Cari Catatan --- {RESET}")
    
    # Cek apakah ada catatan
    if len(catatan) == 0:
        print(f"{MERAH}⚠️  Belum ada catatan belajar. Silakan tambahkan catatan terlebih dahulu!{RESET}")
        return
    
    # Meminta keyword pencarian
    keyword = input(f"{KUNING}🔎 Masukkan kata kunci pencarian (topik/mapel): {RESET}").strip().lower()
    
    # Mencari catatan yang sesuai
    hasil_cari = []
    for item in catatan:
        if keyword in item["topik"].lower() or keyword in item["mapel"].lower():
            hasil_cari.append(item)
    
    # Menampilkan hasil pencarian
    if len(hasil_cari) == 0:
        print(f"{MERAH}❌ Catatan dengan kata kunci '{keyword}' tidak ditemukan!{RESET}")
        return
    
    print(f"\n{HIJAU}✅ Ditemukan {len(hasil_cari)} hasil pencarian:{RESET}")
    print(f"\n{BOLD}{KUNING}{'No':<5} {'📚 Mapel':<18} {'🎯 Topik':<22} {'⏱️  Durasi':<12}{RESET}")
    print(f"{KUNING}{'═' * 60}{RESET}")
    
    for i, item in enumerate(hasil_cari, 1):
        mapel = item["mapel"]
        topik = item["topik"]
        durasi = item["durasi"]
        
        print(f"{PUTIH}{i:<5} {mapel:<18} {topik:<22} {durasi:<12}{RESET}")
    
    print(f"{KUNING}{'═' * 60}{RESET}")

def hapus_catatan():
    print(f"\n{BIRU}{BOLD}🗑️  --- Hapus Catatan --- {RESET}")
    
    # Cek apakah ada catatan
    if len(catatan) == 0:
        print(f"{MERAH}⚠️  Belum ada catatan belajar. Tidak ada yang bisa dihapus!{RESET}")
        return
    
    # Menampilkan daftar catatan
    print(f"\n{BOLD}{KUNING}{'No':<5} {'📚 Mapel':<18} {'🎯 Topik':<22} {'⏱️  Durasi':<12}{RESET}")
    print(f"{KUNING}{'═' * 60}{RESET}")
    
    for i, item in enumerate(catatan, 1):
        mapel = item["mapel"]
        topik = item["topik"]
        durasi = item["durasi"]
        
        print(f"{PUTIH}{i:<5} {mapel:<18} {topik:<22} {durasi:<12}{RESET}")
    
    print(f"{KUNING}{'═' * 60}{RESET}")
    
    # Meminta nomor catatan yang akan dihapus
    while True:
        try:
            nomor = int(input(f"\n{KUNING}Pilih nomor catatan yang akan dihapus (0 untuk batal): {RESET}"))
            if nomor == 0:
                print(f"{HIJAU}✅ Penghapusan dibatalkan.{RESET}")
                return
            elif 1 <= nomor <= len(catatan):
                # Konfirmasi penghapusan
                catatan_dipilih = catatan[nomor - 1]
                print(f"\n{MERAH}⚠️  Apakah Anda yakin ingin menghapus:?{RESET}")
                print(f"{PUTIH}Mapel: {catatan_dipilih['mapel']}{RESET}")
                print(f"{PUTIH}Topik: {catatan_dipilih['topik']}{RESET}")
                
                konfirmasi = input(f"{KUNING}Ketik 'ya' untuk menghapus: {RESET}").lower()
                if konfirmasi == "ya":
                    catatan.pop(nomor - 1)
                    print(f"{HIJAU}✅ Catatan berhasil dihapus!{RESET}")
                else:
                    print(f"{HIJAU}✅ Penghapusan dibatalkan.{RESET}")
                return
            else:
                print(f"{MERAH}❌ Nomor tidak valid! Pilih antara 1 sampai {len(catatan)}.{RESET}")
        except ValueError:
            print(f"{MERAH}❌ Masukan tidak valid! Silakan masukkan angka.{RESET}")

def edit_catatan():
    print(f"\n{BIRU}{BOLD}✏️  --- Edit Catatan --- {RESET}")
    
    # Cek apakah ada catatan
    if len(catatan) == 0:
        print(f"{MERAH}⚠️  Belum ada catatan belajar. Tidak ada yang bisa diedit!{RESET}")
        return
    
    # Menampilkan daftar catatan
    print(f"\n{BOLD}{KUNING}{'No':<5} {'📚 Mapel':<18} {'🎯 Topik':<22} {'⏱️  Durasi':<12}{RESET}")
    print(f"{KUNING}{'═' * 60}{RESET}")
    
    for i, item in enumerate(catatan, 1):
        mapel = item["mapel"]
        topik = item["topik"]
        durasi = item["durasi"]
        
        print(f"{PUTIH}{i:<5} {mapel:<18} {topik:<22} {durasi:<12}{RESET}")
    
    print(f"{KUNING}{'═' * 60}{RESET}")
    
    # Meminta nomor catatan yang akan diedit
    while True:
        try:
            nomor = int(input(f"\n{KUNING}Pilih nomor catatan yang akan diedit (0 untuk batal): {RESET}"))
            if nomor == 0:
                print(f"{HIJAU}✅ Pengeditan dibatalkan.{RESET}")
                return
            elif 1 <= nomor <= len(catatan):
                catatan_terpilih = catatan[nomor - 1]
                break
            else:
                print(f"{MERAH}❌ Nomor tidak valid! Pilih antara 1 sampai {len(catatan)}.{RESET}")
        except ValueError:
            print(f"{MERAH}❌ Masukan tidak valid! Silakan masukkan angka.{RESET}")
    
    # Menampilkan menu edit
    print(f"\n{KUNING}📝 Apa yang ingin Anda edit?{RESET}")
    print(f"{HIJAU}1. Mapel{RESET}")
    print(f"{HIJAU}2. Topik{RESET}")
    print(f"{HIJAU}3. Durasi{RESET}")
    print(f"{HIJAU}0. Batal{RESET}")
    
    pilihan_edit = input(f"\n{KUNING}Pilih opsi (0-3): {RESET}")
    
    if pilihan_edit == "0":
        print(f"{HIJAU}✅ Pengeditan dibatalkan.{RESET}")
    elif pilihan_edit == "1":
        # Edit mapel
        print(f"\n{KUNING}📚 Pilih mata pelajaran baru:{RESET}")
        for i, pelajaran in enumerate(DAFTAR_MAPEL, 1):
            print(f"{HIJAU}{i:2}. {pelajaran}{RESET}")
        
        while True:
            try:
                pilihan_mapel = int(input(f"\n{KUNING}Pilih nomor mapel (1-{len(DAFTAR_MAPEL)}): {RESET}"))
                if 1 <= pilihan_mapel <= len(DAFTAR_MAPEL):
                    catatan_terpilih["mapel"] = DAFTAR_MAPEL[pilihan_mapel - 1]
                    print(f"{HIJAU}✅ Mapel berhasil diubah menjadi {catatan_terpilih['mapel']}!{RESET}")
                    break
                else:
                    print(f"{MERAH}❌ Pilihan tidak valid!{RESET}")
            except ValueError:
                print(f"{MERAH}❌ Masukan tidak valid!{RESET}")
    
    elif pilihan_edit == "2":
        # Edit topik
        topik_baru = input(f"{KUNING}🎯 Masukkan topik baru: {RESET}").strip().title()
        catatan_terpilih["topik"] = topik_baru
        print(f"{HIJAU}✅ Topik berhasil diubah menjadi {topik_baru}!{RESET}")
    
    elif pilihan_edit == "3":
        # Edit durasi
        while True:
            try:
                durasi_baru = int(input(f"{KUNING}⏱️  Masukkan durasi baru (menit): {RESET}"))
                if durasi_baru <= 0:
                    print(f"{MERAH}❌ Durasi harus lebih dari 0 menit!{RESET}")
                    continue
                catatan_terpilih["durasi"] = durasi_baru
                print(f"{HIJAU}✅ Durasi berhasil diubah menjadi {durasi_baru} menit!{RESET}")
                break
            except ValueError:
                print(f"{MERAH}❌ Masukan tidak valid! Silakan masukkan angka.{RESET}")
    else:
        print(f"{MERAH}❌ Pilihan tidak valid!{RESET}")

def menu():
    print(f"\n{BOLD}{BIRU}╔════════════════════════════════════════╗{RESET}")
    print(f"{BOLD}{BIRU}║{RESET}{BOLD}✨ === STUDY LOG APP === ✨{RESET}{BOLD}{BIRU}║{RESET}")
    print(f"{BOLD}{BIRU}╚════════════════════════════════════════╝{RESET}")
    print(f"{KUNING}1️⃣  Tambah catatan belajar{RESET}")
    print(f"{KUNING}2️⃣  Lihat catatan belajar{RESET}")
    print(f"{KUNING}3️⃣  Total waktu belajar{RESET}")
    print(f"{KUNING}4️⃣  Filter per mapel{RESET}")
    print(f"{KUNING}5️⃣  Cari catatan{RESET}")
    print(f"{KUNING}6️⃣  Edit catatan{RESET}")
    print(f"{KUNING}7️⃣  Hapus catatan{RESET}")
    print(f"{MERAH}8️⃣  Keluar{RESET}")

while True:
    menu()
    pilihan = input(f"\n{BOLD}{BIRU}Pilih menu (1-8): {RESET}")

    if pilihan == "1":
        tambah_catatan()
    elif pilihan == "2":
        lihat_catatan()
    elif pilihan == "3":
        total_waktu()
    elif pilihan == "4":
        filter_per_mapel()
    elif pilihan == "5":
        cari_catatan()
    elif pilihan == "6":
        edit_catatan()
    elif pilihan == "7":
        hapus_catatan()
    elif pilihan == "8":
        print(f"\n{HIJAU}{BOLD}🎉 Terima kasih, terus semangat belajar! 🎉{RESET}\n")
        break
    else:
        print(f"{MERAH}❌ Pilihan tidak valid! Silakan pilih 1-8.{RESET}")