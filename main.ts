// THE WORLD TODAY — news-image-20261206 entry program.
//
// Copies the front-page image this repository holds (entry.png, drawn by
// render.py) to the output directory as entry.png, after checking the
// competition's image gate: a whole PNG, 1024x1024, at most 1 MiB.
// Node 22, standard library only, no network. Deterministic: the output
// bytes are exactly the repository's entry.png bytes on every run.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1024 * 1024;
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;

function fail(message) {
  console.error(`entry: ${message}`);
  process.exit(1);
}

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

let bytes;
try {
  bytes = readFileSync(source);
} catch {
  fail(`cannot read ${source}`);
}

if (bytes.length > MAX_BYTES) {
  fail(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
}
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  fail("entry.png is not a PNG file");
}
if (bytes.length < 33 || bytes.toString("ascii", 12, 16) !== "IHDR") {
  fail("entry.png has no IHDR chunk");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
  fail(`entry.png is ${width}x${height}, expected 1024x1024`);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "out";
mkdirSync(outDir, { recursive: true });
const dest = join(outDir, "entry.png");
copyFileSync(source, dest);

const written = statSync(dest).size;
if (written !== bytes.length) {
  fail(`wrote ${written} bytes, expected ${bytes.length}`);
}
console.log(`entry: wrote ${dest} (${written} bytes, 1024x1024 PNG)`);
