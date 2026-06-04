# ai-penilai-lomba-burung# 🦅 
AI Audio-Based Bird Classification & Scoring System

Project prototype AI berbasis Python untuk melakukan penilaian lomba burung berkicau secara otomatis dan objektif menggunakan analisis karakteristik audio (suara).

## 🚀 Fitur Utama
* **Audio Classification:** Mengklasifikasikan jenis kicauan (*Nembak/Isian*, *Ngerol*, atau *Diam/Macet*) berdasarkan pola frekuensi (Hz) dan kenyaringan suara (dB).
* **Real-time Scoring:** Menghitung poin secara otomatis sesuai dengan kualitas lagu yang dikeluarkan burung di lapangan.
* **Durasi Kerja Tracker:** Melacak total durasi (detik) burung berbunyi selama lomba berlangsung untuk menyaring burung yang "macet".

## 🛠️ Cara Kerja Teknologi (Dunia Nyata)
Di lapangan, suara dari mikrofon sangkar akan diubah menjadi grafik **Mel-Spectrogram** menggunakan pustaka Python `Librosa`. Grafik visual tersebut kemudian dibaca oleh AI untuk menentukan seberapa mewah performa burung tanpa intervensi subjektivitas juri manusia.
