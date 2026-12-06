// main.ts — news-image-6des
// Copies the infographic entry.png (world news of Sunday 6 December 2026)
// to /output/entry.png. The program runs with no network: the image is
// shipped in this repository beside this file, and this program only
// copies it to the output directory.

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });

const dest = join(outDir, "entry.png");
copyFileSync(new URL("./entry.png", import.meta.url), dest);
const size = statSync(dest).size;
if (size === 0) throw new Error("entry.png copied but empty");
console.log(`Wrote entry.png to ${dest} (${size} bytes)`);
