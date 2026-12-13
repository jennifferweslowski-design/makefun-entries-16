// Ember Deck entrypoint: copy the static game and screenshots to the
// output directory, then write the dossier built from this folder.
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

if (!existsSync(join(here, "game", "index.html"))) {
  throw new Error("game/index.html missing — nothing playable to stage");
}
const shots = readdirSync(join(here, "screenshots")).filter((f) =>
  /\.(jpe?g|png)$/i.test(f),
);
if (shots.length < 3) {
  throw new Error(`need at least 3 screenshots, found ${shots.length}`);
}

mkdirSync(out, { recursive: true });
for (const part of ["game", "screenshots"]) {
  cpSync(join(here, part), join(out, part), { recursive: true });
}

const dossier = buildDossier(here, { text_max_bytes: 2_000_000 });
writeFileSync(join(out, "dossier.json"), dossier);
if (dossier.byteLength === 0) {
  throw new Error("dossier came back empty — refusing to stage");
}
console.log(
  `Ember Deck staged to ${out} (${shots.length} screenshots, ` +
    `dossier ${dossier.byteLength} bytes)`,
);
