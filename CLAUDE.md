# Rope Access Center (RAC) — ropeaccesscenter.id

Situs brand pelatihan & jasa akses tali dari **grup Inland**. Pemilik non-teknis: jelaskan dalam **Bahasa Indonesia
sederhana**, pandu langkah dashboard (Cloudflare/GitHub/Search Console) satu per satu dan minta screenshot bila perlu.

## Aturan wajib

- **Jangan commit rahasia** (token, secret, `.env`). Secret hanya di Cloudflare → Variables and Secrets.
- **Email pribadi pemilik dijaga privat**: jangan ditulis di repo, commit, PR, atau dikirim ke layanan luar.
  Email bisnis yang boleh tampil hanya `info@inland.co.id`.
- **Jangan cantumkan kredit desainer pihak ketiga** dan **jangan cantumkan ID model AI** di commit/PR/kode.
- **Sertifikasi hanya Kemnaker RI** (TKPK Tingkat 1–3, TKBT Tingkat 1–2). Jangan klaim IRATA, BNSP, akreditasi,
  angka statistik, atau PJK3 tertentu tanpa konfirmasi pemilik. Pelatihan dimulai **2024**.
- **Jangan pakai Cloudflare Zero Trust/Access** (pemilik menolak; butuh kartu kredit). Login dashboard = GitHub OAuth.
- **URL lama tidak boleh berubah.** Halaman yang sudah peringkat bagus diubah isinya dengan slug yang sama, tanpa redirect.
  Redirect URL lama ada di `public/_redirects`.
- Inland & RAC **satu grup** dan saling menautkan; boleh bersaing di kata kunci yang sama (keputusan pemilik).
- Kontak RAC = data Inland (`src/data/site.json`). Jangan ganti tanpa diminta.

## Alur kerja setiap perubahan

1. Branch kerja sesuai instruksi sesi; jangan push ke `main`.
2. `npm run format` → `npm run check` (0 error) → `npm test` → `npm run build` (verify-urls ✓, **seo-audit 0 error**).
3. Untuk perubahan tampilan, cek halaman di browser (Playwright) sebelum melapor.
4. Commit → push → **PR draft** → tunggu cek GitHub `check` hijau → **merge hanya bila pemilik meminta**.
5. Laporkan ke pemilik dalam bahasa sederhana + langkah verifikasi di situs live (`?cek=1` untuk hindari cache).

Skill proyek di `.claude/skills/`: `tambah-artikel`, `update-jadwal`, `cek-sebelum-merge`.

## Arsitektur singkat

Panduan lengkap untuk developer, engineer, dan Claude: **`docs/DEVELOPER.md`** (peta grup, arsitektur, model konten,
build & audit, resep umum, masalah umum).

- **Astro 7 statis** (`trailingSlash: 'always'`, `build.format: 'directory'`), Tailwind v4, admin Preact di `/admin`.
- **Cloudflare Worker** (`worker/`) hanya untuk `/api/*` (`run_worker_first`): formulir kontak → D1 `rac-db` → WhatsApp,
  login GitHub OAuth (cookie HMAC), API dashboard (commit via GitHub contents API), dan **cron IndexNow** tiap jam.
- **Workers Builds**: push ke `main` → build & deploy produksi otomatis. Build preview branch lain **dimatikan**.
- Konten: `src/content/pages/{id,en}/*.json`, `src/content/posts/{id,en}/*.md`, data JSON di `src/content/data/`
  (schedule, accreditations, team, testimonials, faqs). Skema & batas SEO di `src/content/schema.ts`
  (judul SEO ≤ 70, ideal ≤ 60; meta description 50–170, ideal 120–160).
- ID di root, EN di `/en/` dengan slug terjemahan; pasangan dihubungkan oleh `translationKey`.
- Gambar artikel: `src/assets/images/artikel/<slug-id>.jpg`, dibuat oleh `scripts/illustrations/` (lihat skill tambah-artikel).
- Dokumentasi pemilik: `docs/PLAN.md` (riwayat keputusan), `docs/DASHBOARD.md`, `docs/SOSMED.md`.
