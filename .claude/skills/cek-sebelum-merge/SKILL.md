---
name: cek-sebelum-merge
description: Gunakan sebelum melaporkan pekerjaan selesai, membuat PR, atau menggabungkan PR di repo RAC. Daftar periksa verifikasi berbasis bukti.
---

# Cek sebelum merge

Jangan bilang "selesai" atau "lolos" tanpa melihat output perintahnya sendiri.

## Perintah wajib (urut)

```bash
npm run format          # lalu: npm run format:check
npm run check           # harus "0 errors"
npm test                # semua lulus
npm run build           # verify-urls ✓ dan "[seo-audit] ✓ 0 error"
```

## Periksa diff

- `git diff --stat origin/main` — hanya file yang memang dimaksud.
- Tidak ada rahasia, email pribadi pemilik, kredit desainer pihak ketiga, atau ID model AI.
- Konten ID & EN berpasangan (`translationKey` sama); slug lama tidak berubah; tautan internal memakai URL yang ada.
- Klaim faktual punya sumber; tidak ada klaim sertifikasi selain Kemnaker RI.
- Perubahan tampilan: screenshot dicek (desktop; mobile bila menyentuh layout).

## PR & merge

1. Commit (pesan Bahasa Indonesia, jelas) → push branch kerja → PR **draft** dengan ringkasan + daftar pengujian.
2. Tunggu cek GitHub `check` = success (`gh api repos/<repo>/commits/<sha>/check-runs`).
3. **Merge hanya bila pemilik meminta** ("merge PR #N"): tandai ready for review → squash merge dengan `sha` head.
4. Beri tahu pemilik cara mengecek di situs live dan langkah lanjutan (Search Console, dashboard) bila ada.
