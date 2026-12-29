// Builds the public website into _site/: the app page as a full HTML document plus only the audio it plays
// (original MP3s, sound packs and seamless loops; recordings inside packs are not shipped twice).
// With MEDIA_BASE set (the public address of the Cloudflare R2 bucket), the audio goes to _media/ for upload to R2
// instead, and the page loads it from there; GitHub Pages then only carries the page itself.
//   node --no-warnings build/make-site.mjs            (audio next to the page)
//   MEDIA_BASE=https://pub-xxxx.r2.dev/ node --no-warnings build/make-site.mjs
import { readFileSync, writeFileSync, mkdirSync, copyFileSync, readdirSync, existsSync, rmSync } from 'node:fs';
const OUT = '_site'; const BASE = process.env.MEDIA_BASE ? process.env.MEDIA_BASE.trim().replace(/\/*$/, '/') : '';
const AUDIO = BASE ? '_media' : `${OUT}/media`;
rmSync(OUT, { recursive: true, force: true }); rmSync('_media', { recursive: true, force: true }); mkdirSync(OUT, { recursive: true }); mkdirSync(`${AUDIO}/sp`, { recursive: true });
const page = readFileSync('site/index.html', 'utf8');
const media = BASE ? `<script>window.SW_MEDIA=${JSON.stringify(BASE)}</script><link rel="preconnect" href="${new URL(BASE).origin}" crossorigin>` : '';
writeFileSync(`${OUT}/index.html`, `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="SoundWell: free sound effects, real recordings, music loops and a beat sequencer. Every sound is CC0, free for anything, no credit needed.">
<meta property="og:title" content="SoundWell · free sound effects and music"><meta property="og:description" content="Thousands of free CC0 sounds, real recordings and music tools, made by Helion Design Labs.">
${media}</head><body>${page}</body></html>`);
const loops = new Set(JSON.parse(readFileSync('build/freesound.json', 'utf8')).sounds.filter((s) => s.loop).map((s) => s.slug + '.mp3'));
let n = 0;
for (const f of readdirSync('site/media')) { if (!f.endsWith('.mp3')) continue; if (f.startsWith('fs-') && !loops.has(f)) continue; copyFileSync(`site/media/${f}`, `${AUDIO}/${f}`); n++; }
for (const f of readdirSync('site/media/sp')) { copyFileSync(`site/media/sp/${f}`, `${AUDIO}/sp/${f}`); n++; }
// the Songwriter's rhyming dictionary and thesaurus (built from the public-domain Moby lists by build/words.py)
if (existsSync('site/words')) { mkdirSync(`${OUT}/words`, { recursive: true }); for (const f of readdirSync('site/words')) copyFileSync(`site/words/${f}`, `${OUT}/words/${f}`); }
writeFileSync(`${OUT}/.nojekyll`, ''); if (existsSync('site/CNAME')) copyFileSync('site/CNAME', `${OUT}/CNAME`);
console.log(`_site ready: ${n} audio files in ${AUDIO}${BASE ? ` (served from ${BASE})` : ''}`);
