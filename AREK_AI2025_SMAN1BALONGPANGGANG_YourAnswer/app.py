import random
import os
import time

# --- DATABASE LATIHAN DENGAN DESKRIPSI ---

DATABASE_LATIHAN = [
    # Tanpa Alat
    {"nama": "Jumping Jacks", "target_otot": ["full_body"], "alat": "tanpa_alat", "kesulitan": ["pemula", "menengah", "lanjut"], "deskripsi": "Lompat sambil membuka kaki & tangan ke atas, lalu kembali ke posisi awal. Gerakan kardio klasik."},
    {"nama": "Bodyweight Squat", "target_otot": ["lower"], "alat": "tanpa_alat", "kesulitan": ["pemula", "menengah", "lanjut"], "deskripsi": "Tekuk lutut seperti akan duduk di kursi, jaga punggung lurus dan dada tegap. Kembali ke atas."},
    {"nama": "Push-up", "target_otot": ["upper", "core"], "alat": "tanpa_alat", "kesulitan": ["menengah", "lanjut"], "deskripsi": "Posisi plank, turunkan dada hingga hampir menyentuh lantai, lalu dorong tubuh kembali ke atas."},
    {"nama": "Knee Push-up", "target_otot": ["upper", "core"], "alat": "tanpa_alat", "kesulitan": ["pemula"], "deskripsi": "Sama seperti push-up, tapi dengan tumpuan pada lutut untuk membuatnya lebih ringan."},
    {"nama": "Plank", "target_otot": ["core"], "alat": "tanpa_alat", "kesulitan": ["pemula", "menengah", "lanjut"], "deskripsi": "Tahan posisi seperti akan push-up dengan tumpuan pada siku. Jaga tubuh lurus dari kepala hingga kaki."},
    {"nama": "Lunges", "target_otot": ["lower"], "alat": "tanpa_alat", "kesulitan": ["pemula", "menengah", "lanjut"], "deskripsi": "Langkahkan satu kaki ke depan dan tekuk kedua lutut hingga membentuk sudut 90 derajat."},
    {"nama": "Glute Bridge", "target_otot": ["lower", "core"], "alat": "tanpa_alat", "kesulitan": ["pemula", "menengah"], "deskripsi": "Berbaring telentang, tekuk lutut, dan angkat pinggul setinggi mungkin, lalu turunkan perlahan."},
    {"nama": "Burpees", "target_otot": ["full_body"], "alat": "tanpa_alat", "kesulitan": ["menengah", "lanjut"], "deskripsi": "Dari berdiri, jongkok, tendang kaki ke belakang (posisi push-up), kembali jongkok, lalu lompat ke atas."},
    {"nama": "Crunches", "target_otot": ["core"], "alat": "tanpa_alat", "kesulitan": ["pemula", "menengah"], "deskripsi": "Berbaring telentang, tekuk lutut, dan angkat bahu dari lantai menggunakan otot perut."},
    {"nama": "Leg Raises", "target_otot": ["core"], "alat": "tanpa_alat", "kesulitan": ["menengah", "lanjut"], "deskripsi": "Berbaring telentang, angkat kedua kaki yang lurus ke atas hingga 90 derajat, lalu turunkan perlahan."},
    {"nama": "Jump Squat", "target_otot": ["lower", "full_body"], "alat": "tanpa_alat", "kesulitan": ["lanjut"], "deskripsi": "Lakukan squat seperti biasa, namun dorong tubuh ke atas dengan lompatan eksplosif."},
    {"nama": "High Knees", "target_otot": ["full_body"], "alat": "tanpa_alat", "kesulitan": ["pemula", "menengah", "lanjut"], "deskripsi": "Berlari di tempat sambil mengangkat lutut setinggi mungkin secara bergantian."},

    # Dengan Dumbbell
    {"nama": "Goblet Squat", "target_otot": ["lower"], "alat": "dumbbell", "kesulitan": ["menengah", "lanjut"], "deskripsi": "Lakukan squat sambil memegang satu dumbbell secara vertikal di depan dada."},
    {"nama": "Dumbbell Bicep Curl", "target_otot": ["upper"], "alat": "dumbbell", "kesulitan": ["pemula", "menengah", "lanjut"], "deskripsi": "Berdiri tegak, angkat dumbbell ke arah bahu dengan menekuk siku, lalu turunkan perlahan."},
    {"nama": "Dumbbell Overhead Press", "target_otot": ["upper"], "alat": "dumbbell", "kesulitan": ["pemula", "menengah", "lanjut"], "deskripsi": "Angkat dumbbell dari bahu lurus ke atas kepala hingga lengan lurus."},
    {"nama": "Dumbbell Row", "target_otot": ["upper"], "alat": "dumbbell", "kesulitan": ["pemula", "menengah", "lanjut"], "deskripsi": "Bungkukkan badan, punggung lurus, lalu tarik dumbbell ke arah pinggang, rasakan kontraksi punggung."},
    {"nama": "Dumbbell Lunges", "target_otot": ["lower"], "alat": "dumbbell", "kesulitan": ["menengah", "lanjut"], "deskripsi": "Lakukan gerakan lunges sambil memegang dumbbell di kedua sisi tubuh untuk menambah beban."},

    # Dengan Resistance Band
    {"nama": "Banded Glute Bridge", "target_otot": ["lower", "core"], "alat": "resistance_band", "kesulitan": ["pemula", "menengah", "lanjut"], "deskripsi": "Lakukan glute bridge dengan band melingkari paha di atas lutut. Jaga lutut tetap terbuka."},
    {"nama": "Band Pull-Apart", "target_otot": ["upper"], "alat": "resistance_band", "kesulitan": ["pemula", "menengah"], "deskripsi": "Pegang band dengan kedua tangan di depan dada, lalu tarik kedua tangan menjauh satu sama lain."},
    {"nama": "Banded Squat", "target_otot": ["lower"], "alat": "resistance_band", "kesulitan": ["menengah", "lanjut"], "deskripsi": "Lakukan squat dengan band melingkari paha. Dorong lutut ke luar melawan tahanan band."},
    {"nama": "Bicep Curl with Band", "target_otot": ["upper"], "alat": "resistance_band", "kesulitan": ["pemula", "menengah"], "deskripsi": "Injak bagian tengah band, pegang ujungnya, lalu lakukan gerakan bicep curl seperti biasa."},
]

# --- FUNGSI BANTUAN ---

def clear_screen():
    """Membersihkan layar terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def dapatkan_input_user(prompt, pilihan):
    """Fungsi generik untuk mendapatkan input valid dari user."""
    while True:
        print(prompt)
        for i, opsi in enumerate(pilihan.values(), 1):
            print(f"  {i}. {opsi.replace('_', ' ').title()}")
        
        try:
            pilihan_user = int(input("\n  Masukkan nomor pilihan Anda: "))
            if 1 <= pilihan_user <= len(pilihan):
                return list(pilihan.keys())[pilihan_user - 1]
            else:
                print("\n  [!] Pilihan tidak valid. Masukkan nomor yang sesuai.\n")
        except ValueError:
            print("\n  [!] Input tidak valid. Harap masukkan nomor.\n")
        time.sleep(1)

# --- FUNGSI KALKULATOR BMI ---
def hitung_bmi():
    """Menghitung BMI dan memberikan rekomendasi latihan."""
    while True:
        clear_screen()
        print("=" * 50)
        print("     KALKULATOR INDEKS MASSA TUBUH (IMT/BMI)")
        print("=" * 50)
        print("\nMasukkan data Anda untuk menghitung BMI:\n")
        
        try:
            # Input berat badan
            berat = float(input("  Berat Badan (kg): "))
            if berat <= 0 or berat > 500:
                print("\n  [!] Berat badan tidak valid. Harap masukkan nilai yang realistis.")
                time.sleep(2)
                continue
            
            # Input tinggi badan
            tinggi = float(input("  Tinggi Badan (cm): "))
            if tinggi <= 0 or tinggi > 300:
                print("\n  [!] Tinggi badan tidak valid. Harap masukkan nilai yang realistis.")
                time.sleep(2)
                continue
            
            # Konversi tinggi ke meter dan hitung BMI
            tinggi_meter = tinggi / 100
            bmi = berat / (tinggi_meter ** 2)
            
            # Tentukan kategori BMI
            if bmi < 18.5:
                kategori = "Kekurangan Berat Badan"
                rekomendasi_latihan = "muscle_gain"
                penjelasan = "Anda perlu menambah massa otot dan berat badan."
                tips = [
                    "Fokus pada latihan kekuatan untuk membangun otot",
                    "Konsumsi kalori lebih banyak dari yang Anda bakar",
                    "Prioritaskan protein dalam diet Anda",
                    "Istirahat yang cukup untuk pemulihan otot"
                ]
            elif 18.5 <= bmi < 25:
                kategori = "Berat Badan Normal"
                rekomendasi_latihan = "stamina"
                penjelasan = "Berat badan Anda ideal! Pertahankan dengan olahraga teratur."
                tips = [
                    "Fokus pada latihan kardio dan stamina",
                    "Kombinasikan dengan latihan kekuatan ringan",
                    "Jaga pola makan seimbang",
                    "Tetap aktif dan konsisten berolahraga"
                ]
            elif 25 <= bmi < 30:
                kategori = "Kelebihan Berat Badan"
                rekomendasi_latihan = "fat_loss"
                penjelasan = "Anda perlu menurunkan berat badan untuk kesehatan optimal."
                tips = [
                    "Fokus pada latihan kardio untuk membakar lemak",
                    "Kombinasikan dengan latihan kekuatan",
                    "Kurangi asupan kalori secara bertahap",
                    "Tingkatkan aktivitas fisik harian"
                ]
            else:  # bmi >= 30
                kategori = "Obesitas"
                rekomendasi_latihan = "fat_loss"
                penjelasan = "Sangat disarankan untuk menurunkan berat badan."
                tips = [
                    "Mulai dengan latihan ringan dan tingkatkan bertahap",
                    "Konsultasi dengan dokter sebelum memulai program intensif",
                    "Fokus pada defisit kalori yang sehat",
                    "Gabungkan kardio dan latihan kekuatan"
                ]
            
            # Tampilkan hasil
            clear_screen()
            print("=" * 50)
            print("     HASIL PERHITUNGAN BMI ANDA")
            print("=" * 50)
            print(f"\n  Berat Badan  : {berat} kg")
            print(f"  Tinggi Badan : {tinggi} cm")
            print(f"  BMI Anda     : {bmi:.2f}")
            print(f"  Kategori     : {kategori}")
            print("\n" + "-" * 50)
            print(f"\n  {penjelasan}")
            print("\n  Tips untuk Anda:")
            for i, tip in enumerate(tips, 1):
                print(f"     {i}. {tip}")
            
            print("\n" + "-" * 50)
            print(f"\n  REKOMENDASI PROGRAM LATIHAN:")
            
            if rekomendasi_latihan == "fat_loss":
                print("     >> FAT LOSS (Bakar Lemak & Kardio)")
                print("       Fokus pada latihan kardio intensitas tinggi")
                print("       untuk membakar kalori dan lemak.")
            elif rekomendasi_latihan == "muscle_gain":
                print("     >> MUSCLE GAIN (Bentuk & Kekuatan Otot)")
                print("       Fokus pada latihan kekuatan untuk membangun")
                print("       massa otot dan meningkatkan berat badan sehat.")
            else:  # stamina
                print("     >> STAMINA (Daya Tahan & Kebugaran)")
                print("       Fokus pada latihan daya tahan untuk menjaga")
                print("       kebugaran dan kesehatan jantung.")
            
            print("\n" + "=" * 50)
            print("\n  Anda bisa menggunakan program latihan utama")
            print("  dengan tujuan yang direkomendasikan di atas!")
            print("\n" + "=" * 50 + "\n")
            
            # Tanya apakah ingin menghitung lagi
            while True:
                lagi = input("\nHitung BMI lagi? (y/n): ").lower()
                if lagi in ['y', 'n']:
                    break
                else:
                    print("[!] Pilihan tidak valid. Masukkan 'y' atau 'n'.")
            
            if lagi == 'n':
                break
                
        except ValueError:
            print("\n  [!] Input tidak valid. Harap masukkan angka yang benar.")
            time.sleep(2)
        except Exception as e:
            print(f"\n  [!] Terjadi kesalahan: {e}")
            time.sleep(2)

# --- FUNGSI UTAMA UNTUK MEMBUAT RENCANA LATIHAN ---

def buat_rencana_latihan(tujuan, durasi, kesulitan, bagian_tubuh, alat):
    # 1. Tentukan parameter latihan berdasarkan tujuan
    parameter_latihan = {}
    if tujuan == 'fat_loss':
        parameter_latihan = {"set": 3, "repetisi": "15-20 repetisi", "istirahat": "30-45 detik"}
    elif tujuan == 'muscle_gain':
        parameter_latihan = {"set": 4, "repetisi": "8-12 repetisi", "istirahat": "60-90 detik"}
    elif tujuan == 'stamina':
        parameter_latihan = {"set": 3, "repetisi": "45 detik kerja, 15 detik istirahat", "istirahat": "30 detik antar latihan"}

    # 2. Tentukan jumlah latihan berdasarkan durasi
    jumlah_latihan = {10: 4, 20: 6, 30: 8}.get(durasi, 6)

    # 3. Filter latihan yang sesuai dari database
    alat_tersedia = ['tanpa_alat']
    if alat != 'tanpa_alat':
        alat_tersedia.append(alat)
        
    latihan_tersedia = [
        latihan for latihan in DATABASE_LATIHAN
        if kesulitan in latihan["kesulitan"] and
           latihan["alat"] in alat_tersedia
    ]
    
    pilihan_latihan = []

    # 4. Logika Pemilihan Latihan (DISEMPURNAKAN)
    if bagian_tubuh == 'full_body':
        # Pisahkan latihan ke dalam kategori untuk memastikan keseimbangan
        upper_ex = [l for l in latihan_tersedia if "upper" in l["target_otot"]]
        lower_ex = [l for l in latihan_tersedia if "lower" in l["target_otot"]]
        core_ex = [l for l in latihan_tersedia if "core" in l["target_otot"]]
        full_body_ex = [l for l in latihan_tersedia if "full_body" in l["target_otot"]]
        
        # Acak setiap list kategori
        random.shuffle(upper_ex)
        random.shuffle(lower_ex)
        random.shuffle(core_ex)
        random.shuffle(full_body_ex)

        # Ambil satu dari setiap kategori utama terlebih dahulu (jika ada)
        if lower_ex: pilihan_latihan.append(lower_ex.pop())
        if upper_ex: pilihan_latihan.append(upper_ex.pop())
        if core_ex: pilihan_latihan.append(core_ex.pop())
        
        # Gabungkan sisa latihan dan isi hingga jumlah target tercapai
        sisa_latihan = upper_ex + lower_ex + core_ex + full_body_ex
        random.shuffle(sisa_latihan)
        
        while len(pilihan_latihan) < jumlah_latihan and sisa_latihan:
            pilihan_latihan.append(sisa_latihan.pop())

    else: # Untuk upper, lower, atau core (logika lama masih berlaku)
        latihan_final_filtered = [
            latihan for latihan in latihan_tersedia
            if bagian_tubuh in latihan["target_otot"]
        ]
        if len(latihan_final_filtered) < jumlah_latihan:
            jumlah_latihan = len(latihan_final_filtered)
        
        if jumlah_latihan > 0:
            pilihan_latihan = random.sample(latihan_final_filtered, jumlah_latihan)

    # 5. Tampilkan hasil rencana latihan
    if not pilihan_latihan:
        clear_screen()
        print("="*40)
        print("     GAGAL MEMBUAT RENCANA LATIHAN")
        print("="*40)
        print("\nMaaf, tidak ditemukan kombinasi latihan yang\ncukup untuk kriteria Anda.")
        print("Saran: Coba ganti tingkat kesulitan atau sediakan alat.")
        print("\nKembali ke menu utama dalam 5 detik...")
        time.sleep(5)
        return

    clear_screen()
    print("==============================================")
    print("     RENCANA LATIHAN ANDA TELAH SIAP!")
    print("==============================================")
    print(f"| Tujuan    : {tujuan.replace('_', ' ').title()}")
    print(f"| Durasi    : {durasi} menit")
    print(f"| Tingkat   : {kesulitan.title()}")
    print(f"| Fokus     : {bagian_tubuh.replace('_', ' ').title()}")
    print("----------------------------------------------\n")

    print("PEMANASAN (Wajib, 3-5 Menit):")
    print("   - Lari di tempat (60 detik)")
    print("   - Arm Circles & Leg Swings (60 detik)")
    print("----------------------------------------------\n")

    print("LATIHAN INTI (Main Workout):")
    for i, latihan in enumerate(pilihan_latihan, 1):
        print(f"  {i}. {latihan['nama'].upper()}")
        print(f"     Cara Melakukan: {latihan['deskripsi']}")
        print(f"     Aturan: {parameter_latihan['set']} set x {parameter_latihan['repetisi']}")
    print(f"\n   * Istirahat antar set: {parameter_latihan['istirahat']}")
    print("----------------------------------------------\n")

    print("PENDINGINAN (Penting, 3-5 Menit):")
    print("   - Peregangan statis untuk paha, dada, dan punggung.")
    print("   - Tahan setiap peregangan selama 30 detik.")
    print("==============================================\n")

# --- FUNGSI UTAMA UNTUK MENJALANKAN PROGRAM LATIHAN ---
def main():
    while True:
        clear_screen()
        print("====================================================")
        print("  Selamat Datang di Program Generator Latihan Anda")
        print("====================================================")
        print("\nJawab beberapa pertanyaan untuk mendapatkan\nrekomendasi latihan yang dipersonalisasi.\n")

        tujuan = dapatkan_input_user("Pilih Tujuan Utama Latihan Anda:", {
            'fat_loss': 'Fat Loss (Bakar Lemak & Kardio)',
            'muscle_gain': 'Muscle Gain (Bentuk & Kekuatan Otot)',
            'stamina': 'Stamina (Daya Tahan & Kebugaran)'
        })

        durasi = dapatkan_input_user("\nBerapa lama waktu latihan yang Anda miliki?", {
            10: '10 Menit (Sangat Cepat)',
            20: '20 Menit (Standar)',
            30: '30 Menit (Lengkap)'
        })

        kesulitan = dapatkan_input_user("\nPilih tingkat kebugaran Anda saat ini:", {
            'pemula': 'Pemula (Baru memulai atau jarang olahraga)',
            'menengah': 'Menengah (Sudah terbiasa berolahraga)',
            'lanjut': 'Lanjut (Sangat fit dan butuh tantangan)'
        })

        bagian_tubuh = dapatkan_input_user("\nBagian tubuh mana yang ingin Anda fokuskan?", {
            'full_body': 'Full Body (Seluruh Tubuh, Paling Efektif)',
            'upper': 'Upper Body (Dada, Punggung, Bahu, Lengan)',
            'lower': 'Lower Body (Kaki, Paha, Bokong)',
            'core': 'Core (Perut dan Punggung Bawah)'
        })

        alat = dapatkan_input_user("\nAlat apa yang Anda miliki?", {
            'tanpa_alat': 'Tanpa Alat (Bodyweight)',
            'dumbbell': 'Dumbbell',
            'resistance_band': 'Resistance Band'
        })
        
        clear_screen()
        print("Mempersiapkan rencana latihan terbaik untuk Anda...")
        time.sleep(2) # Memberi jeda untuk efek dramatis

        buat_rencana_latihan(tujuan, durasi, kesulitan, bagian_tubuh, alat)

        while True:
            lagi = input("Apakah Anda ingin membuat rencana lain? (y/n): ").lower()
            if lagi in ['y', 'n']:
                break
            else:
                print("[!] Pilihan tidak valid. Masukkan 'y' atau 'n'.")
        
        if lagi == 'n':
            print("\nTerima kasih! Tetap konsisten dan nikmati prosesnya. Sampai jumpa!")
            break

# --- FUNGSI MENU BERANDA ---
def menu_beranda():
    """Menampilkan menu beranda dengan pilihan fitur."""
    while True:
        clear_screen()
        print("=" * 55)
        print("          SELAMAT DATANG DI FitCLI")
        print("=" * 55)
        print("\n  Program Asisten Kebugaran & Latihan Rumahan Anda\n")
        print("-" * 55)
        print("\n  Pilih menu yang Anda inginkan:\n")
        print("  1. [LATIHAN] Program Latihan Rumahan")
        print("     (Dapatkan rencana latihan yang dipersonalisasi)")
        print("\n  2. [BMI] Kalkulator BMI/IMT")
        print("     (Hitung Indeks Massa Tubuh & dapatkan rekomendasi)")
        print("\n  3. [EXIT] Keluar")
        print("     (Exit dari program)")
        print("\n" + "-" * 55)
        
        try:
            pilihan = input("\n  Masukkan pilihan Anda (1-3): ").strip()
            
            if pilihan == '1':
                # Jalankan program latihan utama
                main()
            elif pilihan == '2':
                # Jalankan kalkulator BMI
                hitung_bmi()
            elif pilihan == '3':
                # Keluar dari program
                clear_screen()
                print("\n" + "=" * 55)
                print("  Terima kasih telah menggunakan FitCLI!")
                print("  Tetap konsisten dan nikmati prosesnya.")
                print("  Sampai jumpa!")
                print("=" * 55 + "\n")
                break
            else:
                print("\n  [!] Pilihan tidak valid. Silakan pilih 1, 2, atau 3.")
                time.sleep(2)
                
        except KeyboardInterrupt:
            print("\n\n  Program dihentikan oleh user.")
            break
        except Exception as e:
            print(f"\n  [!] Terjadi kesalahan: {e}")
            time.sleep(2)

if __name__ == "__main__":
    menu_beranda()