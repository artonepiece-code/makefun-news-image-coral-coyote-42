// main.ts: copy the poster entry.png beside this file to /output/entry.png.
// Standard library only; the grader runs `node /bot/main.ts` with the repository
// read-only at /bot and a writable /output, so the picture is the file we ship.
// Locally: MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const target = join(outDir, 'entry.png');

// entry.png is 1024x1024 and well under the 1 MiB gate, so copying is enough.
copyFileSync(new URL('./entry.png', import.meta.url), target);
console.log(`wrote ${target}`);
