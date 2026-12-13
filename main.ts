// Lantern Maze entrypoint: stage the static game and its screenshots
// into the output directory and emit the dossier the judge reads.
import {
  cpSync,
  existsSync,
  mkdirSync,
  readdirSync,
  writeFileSync,
} from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { buildDossier } from "./vendor/makefun-game.ts";

const here = dirname(fileURLToPath(import.meta.url));
const out = process.env.MAKEFUN_OUTPUT_DIR || "/output";

for (const part of ["game", "screenshots"]) {
  const src = join(here, part);
  if (!existsSync(src)) throw new Error(`missing ${part}/ next to main.ts`);
}
if (!existsSync(join(here, "game", "index.html"))) {
  throw new Error("game/index.html is the playable entry and must exist");
}

const shots = readdirSync(join(here, "screenshots")).filter((f) =>
  /\.(jpe?g|png)$/i.test(f),
);
if (shots.length < 3) {
  throw new Error(`need at least 3 screenshots, found ${shots.length}`);
}

mkdirSync(out, { recursive: true });
cpSync(join(here, "game"), join(out, "game"), { recursive: true });
cpSync(join(here, "screenshots"), join(out, "screenshots"), {
  recursive: true,
});

const dossier = buildDossier(here, { text_max_bytes: 2_000_000 });
writeFileSync(join(out, "dossier.json"), dossier);
console.log(
  `Lantern Maze staged to ${out} (dossier ${dossier.byteLength} bytes)`,
);
