# 📚 Dokumentasi Hermes WhatsApp Utils

## 🎯 Tujuan
Repository ini menyimpan hasil riset & analisis dari interaksi WhatsApp bot bertema **kopi, pertanian, bisnis UMKM** agar:
- User bisa akses kembali kapan saja via link GitHub
- Riset topik sama dikumpulkan di folder yang sama
- Analisis per user terpisah rapi

---

## 📂 Struktur Folder

```
hermes-whatsapp-utils/
├── research/           # Riset mendalam per topik kopi/pertanian/bisnis
│   ├── kopi-arabika/
│   ├── kopi-robusta/
│   ├── budidaya-kopi/
│   ├── pasca-panen/
│   ├── pasaran-kopi/
│   ├── umkm-kopi/
│   ├── sertifikasi/
│   └── teknologi-pertanian/
├── analysis/           # Analisis ringkas & Q&A per user
│   ├── user_6285773106522/
│   └── user_6289658563102/
├── users/              # Data profil & riwayat user
│   ├── profiles.json
│   └── history.json
├── scripts/            # Utility scripts
│   ├── organize_files.py
│   └── whatsapp_handler.py
└── docs/               # Dokumentasi ini
```

---

## 🔧 Scripts

### `organize_files.py` - Core Organizer
```bash
# Save research
python scripts/organize_files.py research 6285773106522 "riset varietas arabika tahan kekeringan" "Konten riset..."

# Save analysis
python scripts/organize_files.py analysis 6285773106522 "harga kopi hari ini" "Konten analisis..."
```

### `whatsapp_handler.py` - Bot Integration
```python
from scripts.whatsapp_handler import handle_user_message

result = handle_user_message("6285773106522", "Tolong riset pupuk organik untuk kopi")
# Returns: {"action": "research_saved", "response": "...", "github_url": "..."}
```

---

## 🌐 GitHub URLs

| Tipe | URL Pattern |
|------|-------------|
| Research Topik | `https://github.com/alsomefuad/hermes-whatsapp-utils/tree/main/research/[topik]` |
| File Research | `https://github.com/alsomefuad/hermes-whatsapp-utils/blob/main/research/[topik]/[file].md` |
| Analisis User | `https://github.com/alsomefuad/hermes-whatsapp-utils/tree/main/analysis/user_[nomor]` |
| File Analisis | `https://github.com/alsomefuad/hermes-whatsapp-utils/blob/main/analysis/user_[nomor]/[file].md` |
| Profil User | `https://github.com/alsomefuad/hermes-whatsapp-utils/blob/main/users/profiles.json` |

---

## 📝 Format File

### Research (`research/[topik]/YYYY-MM-DD_judul.md`)
```markdown
# Judul Riset

**Topik:** kopi-arabika  
**User:** 6285773106522  
**Tanggal:** 2025-08-15 20:30:00  
**Query Asli:** Tolong riset varietas kopi arabika yang tahan kekeringan

---

[Konten riset lengkap: tabel, analisis, rekomendasi, referensi]

---

*Link GitHub: https://github.com/.../research/[topik]/[file].md*
```

### Analysis (`analysis/user_[id]/YYYY-MM-DD_judul.md`)
```markdown
# Judul Analisis

**User:** 6285773106522  
**Tanggal:** 2025-08-15 20:45:00  
**Query:** Harga kopi hari ini berapa?

---

[Konten analisis ringkas: harga, tren, rekomendasi]

---

*Link GitHub: https://github.com/.../analysis/user_[id]/[file].md*
```

---

## 🤖 Integrasi Bot WhatsApp

### Flow Otomatis:
1. User kirim pesan ke bot
2. Bot deteksi intent: `riset` vs `analisis`
3. Bot cari topik existing (fuzzy match)
4. Bot simpan ke folder yang tepat
5. Bot balas dengan **link GitHub** langsung

### Keywords Riset:
```
riset, research, kaji, selidiki, teliti, buatkan riset,
studi, kajian, analisis mendalam, investigasi, eksplorasi
```

---

## 👥 User Profiles (`users/profiles.json`)

```json
{
  "users": {
    "6285773106522": {
      "name": "Petani Kopi",
      "preferred_topics": ["kopi-arabika", "budidaya-kopi"],
      "research_count": 5,
      "analysis_count": 12
    }
  },
  "topic_keywords": {
    "kopi-arabika": ["arabika", "arabica"],
    "budidaya-kopi": ["budidaya", "tanam", "pupuk"]
  }
}
```

---

## 🔄 Update & Maintenance

### Tambah Topik Baru:
1. Edit `users/profiles.json` → `topic_keywords`
2. Atau biarkan auto-deteksi dari query user

### Backup:
```bash
git add . && git commit -m "Update research/analysis" && git push
```

### Sync ke Server Lain:
```bash
git pull origin main
```

---

## 📱 Contoh Response Bot

```
☕ Riset topik **varietas arabika tahan kekeringan** disimpan!

📄 Lihat di GitHub: https://github.com/alsomefuad/hermes-whatsapp-utils/blob/main/research/kopi-arabika/2025-08-15_varietas-tahan-kekeringan.md
```

---

*Dokumentasi v1.0 - Agustus 2025*