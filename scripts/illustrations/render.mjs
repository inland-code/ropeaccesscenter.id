#!/usr/bin/env node
/** Render scripts/illustrations/out/*.svg -> src/assets/images/artikel/<slug>.jpg (1600x1200, mozjpeg q86). */
import { readdirSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import sharp from 'sharp';

const root = new URL('../../', import.meta.url).pathname;
const outDir = join(root, 'scripts/illustrations/out');
const target = join(root, 'src/assets/images/artikel');
const files = readdirSync(outDir).filter((f) => f.endsWith('.svg'));
for (const f of files) {
  const dest = join(target, f.replace(/\.svg$/, '.jpg'));
  await sharp(join(outDir, f), { density: 72 }).resize(1600, 1200).jpeg({ quality: 86, mozjpeg: true }).toFile(dest);
  console.log(`[ilustrasi] ${dest.replace(root, '')}`);
}
rmSync(outDir, { recursive: true, force: true });
