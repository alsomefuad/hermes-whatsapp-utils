# ☕ Hermes WhatsApp Utils - Coffee Farming & Business Research

> **Organized research & analysis repository for WhatsApp bot users**  
> Tema: **Kopi, Pertanian, Bisnis, UMKM, Ekonomi Kreatif**

---

## 🌱 Struktur Repository

```
hermes-whatsapp-utils/
├── research/           # 📊 Riset mendalam per topik
│   ├── kopi-arabika/
│   ├── kopi-robusta/
│   ├── budidaya-kopi/
│   ├── pasaran-kopi/
│   ├── umkm-kopi/
│   └── [topik-baru]/
├── analysis/           # 📈 Analisis ringkas & Q&A per user
│   ├── user_6285773106522/
│   ├── user_6289658563102/
│   └── [user-id]/
├── users/              # 👥 Profil & riwayat user
├── docs/               # 📚 Dokumentasi & panduan
└── scripts/            # 🛠️ Utility scripts
```

---

## 🎯 Aturan Organisasi

### 📊 **Research** (`/research/[topik]/`)
- **Satu folder per topik unik** (misal: `kopi-arabika`, `pasaran-kopi-2024`)
- Jika user tanya **riset lanjutan topik sama** → **tambah file di folder yang sama**
- Jika user tanya **topik beda/tidak mirip** → **buat folder topik baru**
- Format file: `YYYY-MM-DD_desktop-singkat.md`

### 📈 **Analysis** (`/analysis/[user-id]/`)
- **Satu folder per user** (berdasarkan nomor WA)
- File: `YYYY-MM-DD_topik-singkat.md`
- Untuk **Q&A biasa, analisis cepat, ringkasan** tanpa riset mendalam

### 👥 **Users** (`/users/`)
- `profiles.json` - Data user (nomor, nama, preferensi, topik favorit)
- `history.json` - Riwayat semua interaksi per user

---

## 🌿 Tema & Topik Utama (Kopi & Sejenis)

| Kategori | Contoh Topik |
|----------|--------------|
| **Budidaya** | `kopi-arabika`, `kopi-robusta`, `pemupukan-organik`, `pengendalian-hama` |
| **Pasca Panen** | `proses-wet-hulling`, `proses-dry-hulling`, `fermentasi-kopi`, `pengeringan` |
| **Pasar & Harga** | `pasaran-kopi-lokal`, `ekspor-kopi`, `harga-kopi-terkini`, `trend-kopi-spesial` |
| **Bisnis & UMKM** | `branding-kopi`, `pemasaran-digital`, `kemasan-kopi`, `kafe-kopi` |
| **Sertifikasi** | `organic-certification`, `fair-trade`, `geographical-indication` |
| **Teknologi** | `iot-pertanian-kopi`, `blockchain-traceability`, `aplikasi-petani` |

---

## 📝 Format Penamaan File

```
research/kopi-arabika/
├── 2025-01-15_varietas-unggul-sumatera.md
├── 2025-01-20_teknik-pemotongan-pohon.md
└── 2025-02-01_pupuk-organik-kompos.md

analysis/user_6285773106522/
├── 2025-01-15_harga-kopi-hari-ini.md
├── 2025-01-18_cara-membedakan-arabika-robusta.md
└── 2025-02-01_rekomendasi-pupuk-untuk-lahan-saya.md
```

---

## 🔗 Akses Cepat via GitHub

| Tipe | Link Template |
|------|---------------|
| **Research Topik** | `https://github.com/alsomefuad/hermes-whatsapp-utils/tree/main/research/[topik]` |
| **Analisis User** | `https://github.com/alsomefuad/hermes-whatsapp-utils/tree/main/analysis/user_[nomor]` |
| **File Tertentu** | `https://github.com/alsomefuad/hermes-whatsapp-utils/blob/main/research/[topik]/[file].md` |

---

## 🤖 Integrasi WhatsApp Bot

Bot akan:
1. **Deteksi intent** → riset mendalam vs analisis ringkas
2. **Cek topik existing** → cari folder research yang mirip (fuzzy match)
3. **Simpan ke lokasi yang tepat** → research/ atau analysis/
4. **Balas dengan link GitHub** → user buka langsung di browser
5. **Update user profile** → tracking topik favorit, frekuensi

---

## 📌 Contoh Alur

```
User: "Tolong riset varietas kopi arabika yang tahan kekeringan"
    ↓
Bot: Cek research/kopi-arabika/ → ada file varietas?
    ↓
Bot: Buat/tambah file 2025-08-15_varietas-tahan-kekeringan.md
    ↓
Bot: Balas: "Riset selesai! Lihat: https://github.com/.../research/kopi-arabika/2025-08-15_varietas-tahan-kekeringan.md"

User: "Harga kopi hari ini berapa?"
    ↓
Bot: Simpan ke analysis/user_6285773106522/2025-08-15_harga-kopi-hari-ini.md
    ↓
Bot: Balas: "Analisis: ... Link: https://github.com/.../analysis/user_6285773106522/2025-08-15_harga-kopi-hari-ini.md"
```

---

## 🛠️ Development

```bash
# Clone
git clone https://github.com/alsomefuad/hermes-whatsapp-utils.git
cd hermes-whatsapp-utils

# Install deps (jika perlu)
# pip install -r requirements.txt

# Run scripts
python scripts/organize_files.py
```

---

## 📄 Lisensi

MIT License - Bebas digunakan untuk keperluan pertanian kopi & UMKM Indonesia ☕🌱

---

*Dibuat dengan ❤️ untuk komunitas petani kopi & pengusaha kopi Indonesia*