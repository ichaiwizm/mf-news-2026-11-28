// make.fun news-image-20261128 entry: "Saturday 28 November 2026" world-news broadsheet.
// The image (assets/entry.png, 1024x1024 PNG) was drawn by build/render.py from build/stories.py.
// This program only copies those exact bytes to the output directory: no network, fully deterministic.
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./assets/entry.png', import.meta.url);
const bytes = readFileSync(src);

// Sanity checks against the gate: PNG signature, IHDR size and the 1 MiB cap.
const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = PNG_SIG.every((v, i) => bytes[i] === v);
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (!isPng) console.error('entry.png: not a PNG');
if (bytes.length > 1048576) console.error(`entry.png: ${bytes.length} bytes, over 1 MiB`);
if (width > 1024 || height > 1024) console.error(`entry.png: ${width}x${height}, over 1024x1024`);

mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, 'entry.png'), bytes);
console.log(`wrote ${join(outDir, 'entry.png')} (${bytes.length} bytes, ${width}x${height})`);
