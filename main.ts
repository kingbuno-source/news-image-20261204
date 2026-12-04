// news-image-20261204 — entrypoint.
// Copies the pre-built front page (entry.png, drawn at build time by
// build_frontpage.py from verified 4 December 2026 news) to the output
// directory the harness expects. Node 22 standard library only.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const DEST = join(OUT_DIR, "entry.png");

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1048576;
const MAX_DIM = 1024;

const bytes = readFileSync(SRC);
if (bytes.length > MAX_BYTES) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
}
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png is not a PNG");
}
// The file must end with a complete IEND chunk (12 bytes: length 0,
// type "IEND", CRC). A truncated PNG is refused rather than copied.
const IEND = Buffer.from([0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e, 0x44,
  0xae, 0x42, 0x60, 0x82]);
if (!bytes.subarray(bytes.length - 12).equals(IEND)) {
  throw new Error("entry.png has no complete IEND chunk (truncated?)");
}
// IHDR: width and height are big-endian uint32 at offsets 16 and 20.
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > MAX_DIM || height > MAX_DIM) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DEST);

const written = statSync(DEST).size;
if (written !== bytes.length) {
  throw new Error(`short write: ${written} of ${bytes.length} bytes`);
}
console.log(`wrote ${DEST} (${width}x${height}, ${written} bytes)`);
