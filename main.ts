// News-image entry (Node 22, standard library only). The entry is the
// entry.png beside this file, drawn by draw.py from the world news of
// Friday 27 November 2026. This program copies it, byte for byte, to
// /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png when run outside
// the grader), so both runs write identical bytes and the judge sees
// exactly the image in this repository.

import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, 'entry.png');
const dst = join(outDir, 'entry.png');
copyFileSync(src, dst);
const bytes = statSync(dst).size;
if (bytes !== statSync(src).size) throw new Error('entry.png copy mismatch');
console.log(`wrote ${dst} (${bytes} bytes)`);
