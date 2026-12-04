// main.ts — v2 evening iterate, news-image-20261204.
// Copies repo/entry.png to /output/entry.png byte-for-byte after checks.
// Node 22, standard library only. No network, no randomness.
import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const SRC = join(dirname(fileURLToPath(import.meta.url)), "entry.png");
const DST = "/output/entry.png";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const PNG_IEND = Buffer.from([
  0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e, 0x44, 0xae, 0x42, 0x60, 0x82,
]);
const MAX_BYTES = 1024 * 1024; // 1 MiB cap
const MAX_DIM = 1024; // 1024x1024 cap

function fail(message: string): never {
  console.error("main.ts: " + message);
  process.exit(1);
}

if (!existsSync(SRC)) fail("entry.png not found at " + SRC);

const buf = readFileSync(SRC);

if (buf.length > MAX_BYTES) {
  fail(`entry.png is ${buf.length} bytes, over the 1 MiB cap`);
}
if (buf.length < 8 || !buf.subarray(0, 8).equals(PNG_MAGIC)) {
  fail("entry.png does not start with the PNG magic bytes");
}
if (buf.length < 12 || !buf.subarray(buf.length - 12).equals(PNG_IEND)) {
  fail("entry.png does not end with a valid IEND chunk");
}
// IHDR: width at bytes 16-19, height at bytes 20-23, big-endian.
if (buf.length < 24 || buf.toString("ascii", 12, 16) !== "IHDR") {
  fail("entry.png has no IHDR chunk where expected");
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > MAX_DIM || height > MAX_DIM) {
  fail(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}

mkdirSync(dirname(DST), { recursive: true });
writeFileSync(DST, buf);
console.log(`copied entry.png (${buf.length} bytes, ${width}x${height}) to ${DST}`);
