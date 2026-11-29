---
name: update-jadwal
description: Gunakan saat pemilik mengirim jadwal kelas (PDF, screenshot, tabel, atau situs mitra) untuk dimasukkan ke halaman Jadwal RAC.
---

# Update jadwal kelas RAC

Data: `src/content/data/schedule.json` (skema `scheduleItemSchema` di `src/content/schema.ts`).

## 1. Cek dulu, jangan langsung eksekusi

- Ambil hanya program RAC: `course-tkpk-1`, `course-tkpk-2`, `course-tkpk-3`, `course-tkbt-1`, `course-tkbt-2`.
  Program lain (gondola, perancah, crane, forklift, Ahli K3, dll.) **tidak** dimasukkan.
- Pastikan tanggal **belum lewat** — kelas dengan `endDate` < hari ini (WIB) otomatis disembunyikan saat build.
- Cek setiap tanggal dengan Python: mulai & selesai di hari kerja, durasi masuk akal. Laporkan salah ketik sumber
  dan baris yang terpotong ke pemilik, beserta tafsiran Anda.
- Konfirmasi ke pemilik: hubungan dengan penyelenggara (mitra pelatihan), lokasi, dan apakah kuota ditampilkan.

## 2. Format entri

```json
{
  "id": "2027-01-25-tkpk-1",
  "course": "course-tkpk-1",
  "startDate": "2027-01-25",
  "endDate": "2027-01-29",
  "location": { "id": "Jabodetabek", "en": "Greater Jakarta (Jabodetabek)" },
  "seatsTotal": 0,
  "seatsLeft": 0,
  "status": "open",
  "published": true
}
```

- `id` unik `YYYY-MM-DD-<program>`; `seatsTotal: 0` = tanpa angka kuota; status `open|limited|full|request`.
- Kelas satu hari: `startDate` = `endDate`. Urutkan berdasarkan tanggal. Buat file lewat skrip Python + assert jumlah & ID unik.
- Jangan sebut nama mitra di situs kecuali pemilik meminta; intro halaman cukup "bersama mitra pelatihan kami".

## 3. Verifikasi

Build (seo-audit 0 error), lalu cek `/jadwal-pelatihan/` di browser dan jumlah `EducationEvent` di HTML-nya.
Ingatkan pemilik: kelas lewat hilang saat build berikutnya (Cloudflare → Deployments → Retry bila lama tak ada perubahan);
ubah tanggal/status sendiri lewat dashboard → **Jadwal**.
