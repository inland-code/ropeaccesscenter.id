---
name: tambah-artikel
description: Gunakan saat pemilik meminta artikel blog baru, riset kata kunci, atau memperbanyak artikel RAC. Mencakup riset, penulisan ID & EN, ilustrasi merek, SEO, tautan internal, dan verifikasi build.
---

# Tambah artikel RAC

## 1. Riset kata kunci (sebelum menulis)

- Daftar artikel yang sudah ada: `ls src/content/posts/id`. Jangan membuat topik yang tumpang tindih.
- Cari topik yang dicari calon peserta (pelatihan, sertifikasi, karier, peralatan) atau calon klien
  (perawatan gedung, rescue, kepatuhan K3). Pakai WebSearch; catat URL sumber kredibel (Kemnaker/JDIH, BPK, IRATA, BPJS, pabrikan).
- Jangan mengarang angka, pasal, atau masa berlaku. Kalau tidak terverifikasi, tulis secara umum atau tanyakan pemilik.
- Tampilkan daftar usulan judul + kata kunci ke pemilik bila diminta "cek dulu".

## 2. Tulis dua file per artikel

- `src/content/posts/id/<slug-id>.md` dan `src/content/posts/en/<slug-en>.md`, `translationKey` sama (`post-...`).
- Frontmatter (lihat contoh di artikel yang ada): `title`, `seo.title` (≤ 60 karakter, unik — **judul SEO ID dan EN
  tidak boleh sama**), `seo.description` (120–160 karakter), `excerpt`, `category`
  (`sertifikasi|keselamatan|peralatan|layanan|karier|kepatuhan`), `image: artikel/<slug-id>.jpg`, `imageAlt`
  (per bahasa), `publishedAt`, `author: "Tim Rope Access Center"`, `sources` (2–4 URL nyata), `faq` (2–3 tanya-jawab).
- Isi 450–700 kata, subjudul `##`, tabel/daftar bila membantu. Bahasa ramah, akurat, tanpa klaim berlebihan.
- **Tautan internal** (wajib 4+): halaman pelatihan (`/pelatihan-tkpk-tingkat-1/` …), `/jadwal-pelatihan/`,
  layanan terkait, dan 1–3 artikel lain. EN memakai URL `/en/...` (cek slug di `src/content/pages/en/*.json`).
- Tambahkan baris `**Baca juga:**` ke 1–2 artikel lama yang relevan (ID & EN).

## 3. Ilustrasi

1. Tambah fungsi di `scripts/illustrations/articles.py` (pakai primitif di `base.py`: `facade`, `tech`, `rope`,
   `anchor`, `certificate`, `helmet`, `carabiner`, `tower`, `chip`, `check`, `frame(body, 'LABEL')`), daftarkan di `ARTS`
   dengan slug ID. Label netral bahasa, isi penting di area y 100–1100 (kartu dipotong 16:10).
2. `python3 scripts/illustrations/articles.py <slug>` lalu `node scripts/illustrations/render.mjs`
   (butuh `pip install fonttools brotli` bila belum ada).
3. Lihat hasilnya (Read file JPG) dan perbaiki komposisi yang bertabrakan.

## 4. Verifikasi

`npm run format` → `npm run check` → `npm test` → `npm run build` harus **seo-audit 0 error** (judul ganda, link rusak,
alt kosong terdeteksi di sini). Buka satu artikel di browser untuk cek tabel/gambar. Catat ringkasan di `docs/PLAN.md`.

## 5. Setelah merge (sampaikan ke pemilik)

Kirim ulang `sitemap_index.xml` di Search Console dan minta pengindeksan 2–3 URL terpenting. IndexNow (Bing dll.) otomatis.
