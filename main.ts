// The World in One Day — Saturday 5 December 2026. Entrypoint.
//
// The broadsheet is pre-rendered (entry.png, drawn with code, no network)
// and this program publishes it to the harness output directory. It runs
// twice and both runs must write the same bytes, so the program only reads
// the file beside it and copies it verbatim — nothing is generated, dated
// or randomised at run time. The copy is byte-for-byte, so the two harness
// runs produce identical output by construction.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFile, mkdir, readFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const bundled = path.join(here, "entry.png");

function outputDir(): string {
  const given = process.env.MAKEFUN_OUTPUT_DIR;
  return given === undefined || given === "" ? "/output" : given;
}

// Read the first bytes of the bundled file and confirm it is a whole PNG
// of the size the gate allows (at most 1 MiB, at most 1024x1024). This is
// only a local sanity check: the gate itself decides, and a failure here
// must stop the run instead of publishing a file the gate would refuse.
async function checkBundledImage(): Promise<void> {
  const head = await readFile(bundled);
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = pngMagic.every((byte, i) => head[i] === byte);
  if (!isPng) {
    throw new Error("entry.png is not a PNG file");
  }
  if (head.length > 1048576) {
    throw new Error(`entry.png is ${head.length} bytes (gate cap 1048576)`);
  }
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (width > 1024 || height > 1024 || width < 1 || height < 1) {
    throw new Error(`entry.png is ${width}x${height} (gate cap 1024x1024)`);
  }
}

async function publish(): Promise<void> {
  await checkBundledImage();
  const dir = outputDir();
  await mkdir(dir, { recursive: true });
  await copyFile(bundled, path.join(dir, "entry.png"));
}

publish().catch((problem: unknown) => {
  const detail = problem instanceof Error ? problem.message : String(problem);
  console.error(`cannot publish entry.png: ${detail}`);
  process.exit(1);
});
