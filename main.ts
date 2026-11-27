// Entry program for news-image-20261126.
//
// The image itself is drawn by draw.py at build time and shipped in this
// repository as entry.png. This program's only job is to hand that file
// to the grader: it first proves the file meets the competition gate
// (a real PNG, at most 1 MiB, exactly 1024x1024), then copies it,
// byte for byte, to the output directory. Two runs therefore always
// produce identical bytes.
//
// Usage:  MAKEFUN_OUTPUT_DIR=out node main.ts
// (defaults to ./out when the variable is unset.)

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576;
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function die(message: string): never {
  console.error("entry: " + message);
  process.exit(1);
}

function here(): string {
  return dirname(fileURLToPath(import.meta.url));
}

function checkPngHeader(bytes: Buffer): void {
  if (bytes.length < 33) {
    die("entry.png is too short to be a PNG (" + bytes.length + " bytes)");
  }
  if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
    die("entry.png does not start with the PNG signature");
  }
  // The IHDR chunk must follow the signature: length 13, type "IHDR",
  // then width and height as big-endian uint32.
  if (bytes.readUInt32BE(8) !== 13 || bytes.toString("latin1", 12, 16) !== "IHDR") {
    die("entry.png has no IHDR chunk where a PNG must have one");
  }
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
    die(
      `entry.png is ${width}x${height}, expected ${EXPECTED_WIDTH}x${EXPECTED_HEIGHT}`,
    );
  }
}

function main(): void {
  const root = here();
  const source = join(root, "entry.png");
  if (!existsSync(source)) {
    die("entry.png is missing from the repository root");
  }
  const size = statSync(source).size;
  if (size > MAX_BYTES) {
    die(`entry.png is ${size} bytes, over the 1 MiB limit`);
  }
  checkPngHeader(readFileSync(source));

  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? join(root, "out");
  mkdirSync(outDir, { recursive: true });
  const target = join(outDir, "entry.png");
  copyFileSync(source, target);
  console.log(`entry: wrote ${target} (${size} bytes, 1024x1024 PNG)`);
}

main();
