import numpy as np
import time

# =====================================================================
# DATASET SIMULASI KARAKTERISTIK SUARA BURUNG (Frekuensi & Desibel)
# =====================================================================
# Format data: [Frekuensi Rata-rata (Hz), Tingkat Kenyaringan (dB), Durasi (detik)]
# Karakteristik Murai Batu:
# - Nembak (Isian Cililin/Cungko): Frekuensi tinggi, sangat nyaring, durasi pendek-pendek.
# - Ngerol (Suara sambung-menyambung): Frekuensi sedang, nyaring stabil, durasi panjang.
# - Diam/Macet: Frekuensi sangat rendah (hanya suara angin/suasana sekitar).

X_train_audio = np.array([
    [8000, -12, 3],  # Nembak (Isian)
    [8500, -10, 4],  # Nembak (Isian)
    [5000, -15, 12], # Ngerol
    [5500, -14, 15], # Ngerol
    [1200, -45, 1],  # Diam / Suara Angin
    [1000, -50, 2]   # Diam / Suara Sekitar
])

y_train_label = np.array([
    "Nembak (Isian Poin Plus)", "Nembak (Isian Poin Plus)",
    "Ngerol (Poin Standar)", "Ngerol (Poin Standar)",
    "Diam (Tidak Ada Poin)", "Diam (Tidak Ada Poin)"
])

# =====================================================================
# MESIN AI PENILAIAN OTOMATIS (KNN Audio Classifier)
# =====================================================================
class AIPenilaiBurung:
    def __init__(self):
        self.total_poin = 0
        self.durasi_kerja_detik = 0

    def analisis_suara_per_detik(self, frekuensi, desibel, durasi):
        """AI menganalisis potongan suara burung yang masuk"""
        input_suara = np.array([frekuensi, desibel, durasi])
        
        # Hitung kecocokan suara dengan dataset menggunakan jarak Euclidean
        jarak = [np.linalg.norm(input_suara - x) for x in X_train_audio]
        status_suara = y_train_label[np.argmin(jarak)]
        
        # Sistem Poin Otomatis berdasarkan Aturan Lomba
        poin_didapat = 0
        if "Nembak" in status_suara:
            poin_didapat = 50  # Suara isian mewah dapat poin tinggi
            self.durasi_kerja_detik += durasi
        elif "Ngerol" in status_suara:
            poin_didapat = 20  # Suara ngerol standar stabil
            self.durasi_kerja_detik += durasi
        else:
            poin_didapat = 0   # Diam tidak dapat poin
            
        self.total_poin += poin_didapat
        
        # Tampilkan hasil analisis real-time ke layar
        print(f"🔊 Frekuensi: {frekuensi} Hz | Volume: {desibel} dB | Durasi: {durasi}s")
        print(f"🤖 AI Mendeteksi: [ {status_suara} ] -> +{poin_didapat} Poin")
        print("-" * 60)

    def tampilkan_papan_skor(self):
        """Menampilkan akumulasi nilai akhir lomba"""
        print("\n============================================================")
        print("🏆 REKAPITULASI PENILAIAN AI - LOMBA BURUNG KICAU 🏆")
        print("============================================================")
        print(f"⏱️ Total Durasi Burung Berbunyi : {self.durasi_kerja_detik} detik")
        print(f"⭐ TOTAL SKOR AKHIR             : {self.total_poin} Poin")
        
        # Kelayakan Koncer (Juara)
        if self.total_poin >= 100:
            print("🏅 KEPUTUSAN AI: BURUNG LAYAK MENDAPATKAN BENDERA KONCER A (JUARA)!")
        elif self.total_poin >= 40:
            print("🥈 KEPUTUSAN AI: BURUNG AKTIF, LAYAK MENDAPATKAN BENDERA NOMINASI.")
        else:
            print("❌ KEPUTUSAN AI: BURUNG KURANG KERJA DI LAPANGAN (MACET).")
        print("============================================================\n")

# =====================================================================
# SIMULASI JALANNYA LOMBA (Sesi Gantangan 15 Detik Pertama)
# =====================================================================
if __name__ == "__main__":
    print("Memulai Pencatatan Nilai Oleh AI (Kamera & Mic Standby)...\n")
    time.sleep(1)
    
    bot_juri = AIPenilaiBurung()
    
    # Menit 01: Burung langsung nembak suara Cililin selama 3 detik
    bot_juri.analisis_suara_per_detik(frekuensi=8200, desibel=-11, durasi=3)
    time.sleep(1)
    
    # Menit 02: Burung menyambung dengan suara ngerol panjang selama 10 detik
    bot_juri.analisis_suara_per_detik(frekuensi=5200, desibel=-14, durasi=10)
    time.sleep(1)
    
    # Menit 03: Burung sempat ngetriat/diam karena digoda burung sebelah
    bot_juri.analisis_suara_per_detik(frekuensi=1100, desibel=-48, durasi=2)
    time.sleep(1)
    
    # Akhir Lomba: Tampilkan Papan Skor Digital
    bot_juri.tampilkan_papan_skor()
