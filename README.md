# SoundWell

A free, fast, accessible library of sound effects and music. **7,305 original sounds**, all CC0 (public domain): effects, ambience layers, drum hits, tuned notes, and music loops and stems in all 12 keys. Most sounds are synthesized right in the browser from small recipes, so the whole app is one static page plus 168 MP3 files. Everything is mastered to consistent loudness, ambience, reverbs and ensembles are in stereo, and bright synth tones are rendered at double resolution to avoid aliasing.

## The current app: `site/`

`site/index.html` is a single self-contained page (no server, no build step needed to run it):

- **Library layout:** a side menu (Discover, All sounds, Packs, Stem kits, Loops, One-shots, Your creations, Saved, Mixer, Sequencer, Video, Game audio), 104 packs with cover art generated in the browser, and table-style rows with waveform, time, key and BPM. Dark by default, with a light theme.
- **Search** with synonyms, plus filters for type, category, key and tempo. Results load 40 at a time.
- **Cinematic score collection** (1,776 sounds): string ostinatos and pulses, legato strings, brass swells, heroic horn themes, choir, piano with strings, pizzicato, harp, tension beds and orchestral percussion, in all 12 keys at 90 and 120 BPM, plus braams, orchestral hits, swells, risers, timpani, cymbals, harp glissandos, celesta, choir and brass stabs and solo strings. Rendered with band-limited oscillators, detuned ensembles, Karplus-Strong plucked strings and a concert-hall reverb.
- **Spooky and horror collection** (202 sounds): creaks, ghostly whispers, dread drones, jump scares, horror risers, creepy music boxes, breathing, chains, footsteps in the dark, knocks, haunted wind, ghost moans, EVP static, scrapes, tolling bells, haunted organ, reversed swells and haunted-place ambiences.
- **Describe a sound:** type "a heavy wooden door slamming in a church" and get a custom sound (on claude.ai, Claude picks and tunes it; elsewhere it uses the closest keyword match). Creations are saved in the browser.
- **Layer mixer:** stack loops in sync, play one-shots as pads (keys 1–9), and download the mix as WAV.
- **Step sequencer**, modeled on the most-used sequencers (Elektron, Roland TR, Logic's Step Sequencer, FL Studio, Maschine, MPC, Splice Beatmaker):
  - Up to 8 tracks of any library sound, 16/32/64 steps, tempo 60–200 with tap tempo, swing.
  - Four pattern banks (A–D) that switch on the bar, plus a song mode that plays a chain like `AABA`.
  - Per-step edit lanes: velocity, chance, conditions (1:2, 2:4, Fill, 1st…), repeats/ratchets, nudge (micro-timing) and pitch.
  - Per-track length for polymeter, pan, filter, reverb send, choke groups (open/closed hats), mute, solo and a swap-for-similar-sound button.
  - Euclidean rhythms, shift, randomize, copy/paste, duplicate, humanize, undo/redo, and live recording from keys 1–8.
  - Nine genre templates (boom bap, trap, house, techno, lo-fi, reggaeton, drum & bass, afrobeats, cinematic).
  - Save in the browser or as a `.json` file; export the mix as WAV, stems (a WAV per track), or a MIDI file for any DAW.
- **Beat-making partner** in the sequencer:
  - **Describe a beat** (“dusty boom bap at 88 with a lazy snare”) and Claude writes the whole pattern, with a variation and a song chain. Without Claude it starts from the closest genre template.
  - **Make a B section** writes a variation into the next empty pattern; **Add a fill** copies the pattern with a drum fill at the end. Both chain it as `AAAB`.
  - **Beatbox it**: record yourself (“b” kick, “k”/“pf” snare, “ts” hi-hat) after a four-click count-in, or upload a voice memo. SoundWell hears each hit, sorts it and snaps it to the grid.
- **Make it yours (recipe knobs)**: every generated sound has Pitch, Length, Tone, Room and Drive knobs plus 🎲 New take. They change the recipe itself (oscillator pitch without changing length, envelope length, filter brightness, the random seed), so you get a new sound, not an edited copy. Save it to Your creations and use it anywhere, the sequencer included. “5 variations” on a generated sound now exports five real new takes.
- **Sound for video**: open a clip (it never leaves your device), add sounds at any moment on a timeline, drag or nudge them frame by frame, preview in sync, and export a WAV exactly as long as the video (optionally with the video's own sound) plus a CSV cue sheet and a project file.
- **Game audio**: build a pack for your game (from search, saved sounds, creations or “+ Game pack” on any sound), with a name to use in code, number of takes, pitch spread and volume for each sound. Export:
  - **Audio files for any engine**: every take as a 16-bit WAV, a `manifest.json`, a Godot 4 `AudioStreamRandomizer` resource per sound, a Unity `SoundWell.cs` helper (random take, no repeats, pitch spread), and Unreal steps.
  - **Procedural runtime for web games**: `soundwell.js` ships the recipes, not audio. It generates the sounds in the player's browser (in a worker), with a new take on demand: `SoundWell().load()`, `play(name, {volume, pan, rate, loop})`, `refresh(name)`. Plus a `demo.html`. About 170 KB (about 50 KB compressed) however many sounds it holds.
- **Real recordings from Freesound**: top-rated Creative Commons 0 recordings (footsteps, doors, nature, ambiences, animals, vehicles, crowds and more) are pulled in by `build/fetch-freesound.mjs`, checked for quality, trimmed and loudness-matched to the rest of the library. Each one credits its creator in the app. Quality bar: a recording must average at least 4.5 stars from 8 or more Freesound ratings and be widely downloaded; recordings below 4.2 stars were pruned, and their names point at the closest remaining sound (`build/aliases.json`) so saved work keeps playing. Queries marked `"music": true` import played music (drum, guitar, bass, keys, synth, orchestral, vocal and world loops): loops keep their exact length so they repeat cleanly, and tempo and key come from Freesound's analysis or the file name. The generated chord, bass, arpeggio, melody, pad, stem-kit and score loops are retired in favour of these (hidden, but still playable in saved beats and mixes); 808s, synth stabs, chiptune and drum hits stay generated. Edit `build/freesound-queries.json` and push to import more (the GitHub Action needs the `FREESOUND_API_KEY` repository secret), or run it from the Actions tab.
- **Community patterns:** on claude.ai, share patterns to a board everyone with access can load. Sharing needs Contributor access; the owner can remove any pattern.
- **Stem kits** (Neon Groove, Rainy Lo-fi, Epic Trailer) in all 12 keys, and a **song starter** that builds chords, bass, arpeggio, melody and drums in any key.
- **Sound editor:** speed/pitch, reverse, trim, fades, volume, and a pack of 5 natural variations.
- **Scene builder:** describe a scene ("cozy cabin in a thunderstorm") and get a layered soundscape.
- Downloads arrive as `.zip` files (MP3 or WAV plus a license note). Waveforms, keyboard shortcuts, light and dark themes, phone layout.

### Run it locally

```bash
node build/serve.mjs site      # http://localhost:3190
```

Any static file server works too. The page needs its `media/` folder next to it.

### Put it online

Upload the `site/` folder to any static host. No Git integration is required for these:

- **Netlify Drop:** drag the `site` folder onto https://app.netlify.com/drop
- **Cloudflare Pages:** create a project with **Direct Upload** and upload `site`

It also runs on claude.ai as an Artifact, where downloads and the Claude-powered features (Describe a sound, scene builder) use claude.ai's built-in capabilities. On a normal website, downloads use regular browser downloads and those two features fall back to keyword matching.

### Change or add sounds

Everything that generates the library lives in `build/`. See **[build/README.md](build/README.md)** for the pipeline: add a sound family to `build/gens.js`, then rebuild the engine, the waveform data and the page:

```bash
cd build && ./assemble-engine.sh && node --no-warnings build-procedural.mjs && cd ..
# re-inline build/engine-core.js into build/template.html.txt (see build/README.md), then:
node build/build-page.cjs build site/index.html
```

## The original server version

The first version of Soundwell (47 sounds) is a zero-dependency Node server with SQLite search. It is kept here as-is.

### Run it

Requirements: Node 22.5+ (uses the built-in `node:sqlite`) and `ffmpeg` (only for seeding).

```bash
npm run seed     # renders 47 original CC0 sounds + music loops to MP3 and builds the DB
npm start        # http://localhost:3000
npm test         # API tests
```

No `npm install` needed. There are zero dependencies.

#### Import from Freesound (optional)

```bash
FREESOUND_API_KEY=your_key npm run import:freesound -- --queries "rain:Nature,whoosh:Transitions" --pages 2 --peaks
```

Read **docs/ROADMAP.md → Content sourcing** first. Commercial (ad-funded) use of the Freesound API needs their permission.

### Layout

```
server/   index.js (HTTP, static files, Range streaming, CSP) · db.js (schema, FTS5) · search.js (queries, facets)
scripts/  synth.js (tiny DSP kit) · catalog.js (seed sounds) · seed.js · import-freesound.js
web/      index.html · styles.css · app.js · config.js
docs/     COMPETITIVE-ANALYSIS.md · ROADMAP.md
test/     api.test.js
```

### API

| Endpoint | Notes |
|---|---|
| `GET /api/search?q=&kind=sfx\|music&category=A,B&license=CC0&duration=short,medium,long,xlong&mood=&loopable=1&bpm_min=&bpm_max=&sort=relevance\|popular\|newest\|shortest\|longest&page=&per=` | Returns `{ total, page, pages, items, facets }` |
| `GET /api/sounds/:id` | Sound + `similar` |
| `GET /api/sounds/:id/download` | Counts the download, then serves the file |
| `POST /api/sounds/:id/play` | Play counter |
| `GET /api/stats` | Library totals |

## Studio

The Studio is a multitrack arranger in the browser. Up to 16 tracks, each with volume, pan, mute and solo. Sounds go on
tracks as clips on a bar grid: drag to move them (also between tracks), drag the right edge to trim a one-shot or repeat a
loop, drag the left edge to trim the start. Loops are sped up or slowed down to the song tempo ("Fit to tempo", per clip).
Split (S), duplicate (D), delete, undo and redo (Ctrl+Z, Ctrl+Shift+Z), a loop region (drag across the ruler, or L),
a metronome, and snapping to 1/16, 1/8, beat or bar. The song is kept in the browser and can be saved as a project file.
Two shared effects: a reverb (small room to cathedral, from a generated impulse) and a tempo-synced ping-pong delay
with repeats and tone; each track has Rev and Dly sends. In the Sequencer, "Send beat to Studio" puts the current pattern
or song on a Studio track as a seamless loop; the song keeps the pattern, not the audio, and renders it again when opened.
Recording: arm a track (R), press the record button (or R) and play along; the take lands on the armed track, lined
up with the music (the browser's input and output latency are taken off). Recordings stay in the browser (IndexedDB) and
travel inside saved project files. Each clip has fade-in and fade-out handles (top corners) and sliders. A beat sent from
the Sequencer can be opened again with "Edit in Sequencer"; "Update the Studio beat" changes it everywhere it is used, and
"Back to my pattern" returns the Sequencer to what you had.
Count-in (on by default) plays one bar of clicks before recording. Recording with the loop on keeps every pass as a
separate take on one clip; pick the take under the timeline. Each track has an EQ panel (low shelf, sweepable mid, high
shelf, low cut, compressor) with presets: Vocal, Drums, Bass, Warm, Bright, Telephone.
Comping: select a take clip, play, and press 1–9 to switch to that take from the playhead on (the clip is split there).
Automation: press A on a track and choose Volume, Pan, Reverb send or Delay send; click the orange line to add points,
drag them, double-click to remove. Pan and sends follow their points instead of their knobs while they have any. Switching
takes while comping leaves a 30 ms crossfade. Export as WAV or as 192 kbps MP3 (encoded in the browser with lamejs, LGPL,
loaded from cdnjs only when an MP3 is exported).

Tempo changes: put the playhead on a bar and press + Tempo change; the new tempo runs from that bar on. Fitted loops,
the click, the delay and automation follow it, while recordings and one-shots keep their real length. Markers: + Marker
names a section (Intro, Verse, Chorus…); click one to jump there, double-click to loop that section, and press [ or ] to
jump between them. Exports include a markers CSV with each marker's time. Mastering (Gentle for streaming, Loud, Warm,
Bright) adds tone shelves, a glue compressor and a limiter, and brings the exported mix to a target loudness (about −14,
−9 or −12 LUFS, estimated in the browser) with peaks under −1 dB. Per-track files stay unmastered.

A tempo change can glide (over a beat or 1, 2, 4 or 8 bars) instead of jumping; loops, the click and the delay follow the
glide smoothly. Time: the song can be in 4/4, 3/4, 2/4, 5/4, 6/8, 7/8 or 12/8; the grid, bar numbers, snapping, click,
count-in and loops follow it (6/8 and 12/8 click in dotted quarters). The LUFS meter under the transport shows the
master's loudness live (now, 3-second short-term, whole song so far, and peak), K-weighted like broadcast meters; click it
to reset. With mastering on, playback is matched to the export's loudness target.

Hum a loop: press 🎤 Hum a loop, hum, sing or whistle for 1, 2 or 4 bars after a bar of clicks (or upload a voice memo),
and SoundWell tracks the pitch (YIN), splits it into notes (including repeated "da da" notes), snaps them to 16ths and to
the key it hears, and plays them on one of 15 instruments: piano, electric piano, plucked guitar, bass guitar, synth bass,
strings, warm pad, choir, brass, flute, synth lead, organ, marimba, bells or 8-bit. Each melody becomes a seamless loop
on its own track; change its instrument, octave or scale from the clip at any time, and download it as a MIDI file.

After a take you choose its parts: Melody, Chords and Bass, each on its own instrument. Chords are fitted to what you
sang (one per bar, half bar or two bars) from the chords of the key, voiced close together so they move smoothly; to hum
a progression, sing one long note per chord. If a take has clearly low and clearly high notes, the low ones become the
bass and the high ones the melody, so one take gives you both; otherwise the bass plays the chord roots. Fix any note in
the note editor (in the panel, or Edit notes on a Studio clip): drag a note to move it, drag its right edge to stretch
it, click an empty spot to add one, click a note twice to remove it. Changing the key re-fits the chords.

Chords come as triads, sevenths (Am7, Fmaj7, G7, Bm7♭5) or lush 7ths and 9ths (Am9, Fmaj9, G9; 9ths are left out where
they would clash), and can be played held, pulsing in 8ths, strummed (down and up, each string a moment after the last),
as an arpeggio (up, up and down, or fast 16ths) or as a broken chord. To layer parts, leave "Play the song while I hum"
on: the song plays from the bar at the playhead after a bar of count-in, and the new part lands on exactly those bars.
Use headphones so the microphone only hears you.

**Make a song** turns one take into an arrangement in a single tap: pick a style (Pop, Lo-fi, Rock, Ballad or Dance) and
SoundWell adds chords, a bass and drums around your melody, with an intro of chords, a verse with everything and an outro
that fades, marked on the timeline. The drums follow your feel: SoundWell measures whether you sang straight, swung or in a
shuffle, how busy and how syncopated the melody is and where it leans, then writes a two-bar Sequencer beat to match (extra
kicks where the melody pushes, a ghost snare when it's syncopated, shuffled hats for a triplet feel). Turn on **Your voice**
to keep your own recording on its own track as well, so sung words stay in the song next to the instrument version.

With **With a chorus** on (the default), the song runs intro, verse, chorus, outro. The chorus gets its own chords, the
common progression in your key that differs most from the verse (in D minor, B♭ · F after a verse on D minor), with
the melody moved a third higher and its strong notes fitted to the new chords. The chords play with more movement
(held chords pulse, broken chords arpeggiate) and the drums get busier with open hats. Each section's drums are a
Sequencer chain: a crash on the way in and a snare-and-tom fill on the way out. **Build and drop** (on by default for
Dance) ends the verse with a snare roll that speeds up from quarters to 16ths, then a beat of silence before the
chorus hits.

**Voice effects** work on Your voice and on any Studio recording, from the clip's controls or the hum panel:
- **Natural tuning** pulls each note to the nearest note of the key but keeps your vibrato and slides.
- **Hard tuning** snaps to the note frame by frame, for the robotic effect.
- **Harmonies** add one or two voices a third above, a third below or a fifth below, following the key.
- **Double** adds two slightly detuned, slightly late copies panned wide.
- **Vocoder** lays the tone of your voice, band by band (22 bands, 110 Hz to 8 kHz), onto a synth: **robot** plays
  saws on your own notes snapped to the key, **a chord on each note** plays the triad of the key on every note you
  sing, and **the song's chords** (in a clip's controls) plays the chords sounding under the recording when you choose
  it. A little noise in the top bands keeps the s and t sounds clear, and a touch of the dry voice stays in for the words.

The effects are pitch-synchronous overlap-add on the voice's own pitch track, so timing and the character of the voice
stay put. The recording itself is never changed: the effects are settings, applied when it loads, so you can change
or undo them at any time. In a test, a voice sung 37 cents flat came out within 1.4 cents (hard) and 0.3 cents
(natural) of the right notes. Every track has a level meter, and the master has one next to its slider (red when it clips).
Export renders the whole song or the loop region to a 44.1 kHz stereo WAV, optionally with one WAV per track, plus a credits list.

## Songwriter

A songwriting assistant that takes a song from the idea to the backing track, all in the browser.

- **Idea**: the title, what it's about, a mood, a style, a key and a tempo. **Spark an idea** gives a writing prompt,
  title ideas and images for the mood; click one to use it.
- **Structure**: start from a form (pop with a pre-chorus and bridge, simple verse and chorus, story, AABA, or hip-hop
  with a hook and long verses), then add, remove, repeat and reorder sections. A repeat of a chorus keeps the same
  words and chords until you give it its own.
- **Lyrics**: beside every line, its syllable count and its rhyme letter, so you can see the rhyme scheme (ABAB,
  AABB…) at a glance. Lines are checked against the same line of the first section of their kind, so the second verse
  sings to the first verse's tune; pick a hummed melody instead and each line is checked against the notes it has to
  fill. Worn phrases ("heart of gold", "never let you go") are pointed out gently.
- **Word finder**: double-click a word in your lyrics, or type one, for rhymes grouped by syllables, near rhymes,
  similar words and the rhymes already in your song. Click one to swap it in. It knows inflections ("singing" finds
  ringing and clinging; "walkin'" finds stalking).
- **Chords**: one chord a bar, repeating to fill the section (two in a bar as `Am,F`, slash chords like `C/E` put the
  note after the slash in the bass). **Suggest** offers progressions that suit the kind of section in your key.
- **Build it in the Studio**: one tap makes a new Studio song with chords, bass and drums for every section (busier in
  choruses, half-time in a bridge, a snare build into a Dance chorus), a marker per section, and the lyrics, which
  follow the playhead line by line while you hum, sing or record over it. Undo brings back the song you had.
- **Meter**: switch it on to see the stressed syllables of every line (● stressed, · light), how many strong beats
  each line has, and the song's feel (da-DUM, DUM-da…). A line whose beat count differs from the matching line of the
  first section of its kind is flagged, since the beats are what has to line up with the tune.
- **Share**: 🔗 Share makes a link to the whole song; the 🔗 on a section shares just that section. The song travels
  inside the link itself (compressed), so nothing is uploaded. Whoever opens it sees a lyric and chord sheet they can
  print, open in their own Songwriter, or add to their song.
- **Lyric sheet and Print**: the words and chords as a text file, or printed. Studio exports include the lyrics too.
- **Record a line**: in the Studio, click a lyric line to jump to it. **Loop line** loops it, and **Record line** arms
  the Vocals track and records that line again and again in loop takes, so you can keep the best one.

The rhyming dictionary and thesaurus come from the public-domain Moby lists by Grady Ward (Moby Pronunciator II and
Moby Thesaurus II, from Project Gutenberg), rebuilt into `site/words/` by `build/words.py`, which also keeps which syllable of each word carries the stress. They are about 350 KB and
500 KB compressed and load the first time you use the Songwriter. Words are ranked by how often they appear in the
thesaurus, and similar words by how much their own entries overlap, so familiar, close words come first.

## Audio hosting on Cloudflare R2

The website's audio can be served from a Cloudflare R2 bucket instead of GitHub Pages, which lifts the 1 GB Pages limit.
Set these on the GitHub repository (Settings → Secrets and variables → Actions):

- Variables: `R2_BUCKET` (the bucket name) and `R2_PUBLIC_URL` (the bucket's public address, e.g. `https://pub-….r2.dev`)
- Secrets: `R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY` (an R2 API token with Object Read & Write on the bucket)

The bucket needs a CORS rule that allows `GET` from the site's address. Once `R2_PUBLIC_URL` is set, the Publish website
workflow uploads new and changed audio to the bucket and publishes only the page to Pages; without it, audio ships with the page.
