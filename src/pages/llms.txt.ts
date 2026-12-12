import type { APIRoute } from 'astro';
import site from '@/data/site.json';
import { getRoutes } from '@/lib/routes';
import { absoluteUrl } from '@/lib/seo';
import { markdownPath } from '@/lib/markdown';

/** https://llmstxt.org — ringkasan situs untuk mesin AI. Versi lengkap: /llms-full.txt */
const HARI: Record<string, string> = { Mo: 'Senin', Tu: 'Selasa', We: 'Rabu', Th: 'Kamis', Fr: 'Jumat', Sa: 'Sabtu', Su: 'Minggu' };
const jamBuka = site.openingHours
  .map((h) => `${h.days.length > 1 ? `${HARI[h.days[0]!]}–${HARI[h.days.at(-1)!]}` : HARI[h.days[0]!]} ${h.opens}–${h.closes} WIB`)
  .join(', ');
const sosial = Object.values(site.social).filter(Boolean);

export const GET: APIRoute = async () => {
  const routes = (await getRoutes()).filter((r) => !r.entry.data.seo.noindex);
  // Tautan ke versi Markdown (lebih ringkas untuk LLM); HTML ada di URL yang sama tanpa .md.
  const line = (r: (typeof routes)[number]) =>
    `- [${r.entry.data.seo.title}](${absoluteUrl(markdownPath(r.path))}): ${r.entry.data.seo.description}`;
  const body = [
    `# ${site.name}`,
    '',
    `> ${site.description.id}`,
    '',
    `> ${site.description.en}`,
    '',
    `Kontak: ${site.phoneDisplay} (WhatsApp) · ${site.email} · ${site.address.street}, ${site.address.locality} ${site.address.postalCode}`,
    ...(sosial.length ? [`Media sosial: ${sosial.join(' · ')}`] : []),
    '',
    '## Fakta singkat',
    '- Program pelatihan bersertifikat Kemnaker RI: TKPK Tingkat 1, 2, 3 (tenaga kerja pada ketinggian dengan akses tali) dan TKBT Tingkat 1, 2 (tenaga kerja bangunan tinggi).',
    '- Lulusan mendapat sertifikat kompetensi dan lisensi K3 dari Kementerian Ketenagakerjaan RI sesuai ketentuan yang berlaku.',
    '- Pelatihan berjalan sejak 2024; kelas reguler di Jabodetabek bersama mitra pelatihan, kelas in-house untuk perusahaan.',
    `- Jadwal kelas terbaru: ${absoluteUrl('/jadwal-pelatihan/')}`,
    '- Jasa rope access: pembersihan kaca & fasad gedung, perawatan dan perbaikan di ketinggian, inspeksi visual & NDT, standby rescue, penyediaan teknisi bersertifikat.',
    `- Jam buka: ${jamBuka}.`,
    '- Bagian dari grup Inland (https://inland.co.id): jasa arsitek, kontraktor, dan perawatan gedung.',
    '- Satu grup dengan Kanopikaca (https://kanopikaca.id): fabrikasi dan pemasangan kanopi kaca rangka besi hollow.',
    '',
    '## Halaman (Bahasa Indonesia)',
    ...routes.filter((r) => r.kind === 'page' && r.locale === 'id').map(line),
    '',
    '## Artikel',
    ...routes.filter((r) => r.kind === 'post' && r.locale === 'id').map(line),
    '',
    `Konten lengkap dalam satu file: ${absoluteUrl('/llms-full.txt')}`,
    '',
    '## Pages (English)',
    ...routes.filter((r) => r.locale === 'en').map(line),
    '',
  ].join('\n');
  return new Response(body, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
