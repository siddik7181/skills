---
name: bloodshot-video
description: Make a product video as code with Bloodshot (intro, explainer, launch, hype or trailer), with voice-over, original music and a rendered MP4. Use when asked for a product video, intro video, promo or launch film for any product, or when Bloodshot is mentioned. Needs an Apple Silicon Mac.
---

# Product videos with Bloodshot

A film is Blood code that compiles to a binary and renders every frame the same way each time. The templates are two finished films about Optimizely's Mark assistant: working code to adapt, not content to reuse.

| Style | Template | Feels like |
|---|---|---|
| `calm` | 55 s, 960x540 pt at 1080p60 | Bright explainer: problem, meet the product, one feature per scene, end card |
| `hype` | 44 s | Dark trailer: hook, drop, rapid commands, night scene, zoom-out, end card |

## 1. Get the brief

Read the product's own code and docs first. Ask only for what you can't find:
product name, who it is for, the one pain, 3 to 5 real features, brand colours, logo and fonts, style, length, voice or no voice, and which Google Cloud project may be used for voice.

Never invent numbers or features. Label made-up screens and data as samples on the end card. List any bold claim for the user to get approved.

## 2. Storyboard before code

A table of time, picture, on-screen text and voice line. One idea per shot. Hits land on a 120 bpm grid (every 0.5 s). Show it and wait for a yes, unless the user said to just make it. If they name a reference video, make contact sheets of it with `ffmpeg -vf "fps=…,scale=480:-1,tile=4x4"` and look at them.

## 3. Start the film

```sh
~/.claude/skills/bloodshot-video/new-film.sh <name> <calm|hype> [workspace]
cd ~/bloodshot-films && ./scripts/bloodshot build <name>
```

The first run clones Bloodshot at a pinned commit and downloads its compiler. It starts with silent voice files, so it builds straight away.

Files in `src/examples/studies/<name>/`:

| File | Holds |
|---|---|
| `main.blood` | Length, beats, cuts, fonts, the list of measured words |
| `scenes.blood` | What is on screen and when (the story) |
| `kit.blood` | Palette and drawing helpers |
| `shaders.blood` | Backgrounds and the hero object (custom Metal) |
| `sound.blood` | Music and effects written in code, voice cue times, loudness |
| `voice/<name>/lines.json` | Voice name and the lines |

**Replace all of the template's content:** name, words, colours, footer and the orb. Before delivering, `grep -rniE 'mark|optimizely|stride' src/examples/studies/<name> voice/<name>` and check each hit.

## 4. Voice

```sh
python3 -I ~/.claude/skills/bloodshot-video/tts.py voice/<name> --project <id>
```

Sends only the line text to Google Cloud. Use the project the user names, never a production one. Aoede is bright, Charon is deep. It prints each line's length: set the cue times in `sound.blood` from those. If you add or remove lines, change the loop count and the cues with them.

## 5. Edit, look, repeat

```sh
./scripts/bloodshot build <name>
./target/<name> --size 960x540 --scale 1 --stills target/pass --at 1s,5s,12s   # look at them
./target/<name> --lint --json > target/lint.json
./target/<name> --render target/<name>.mp4 --no-verify
./target/<name> --render target/seg.mp4 --from 31s --to 34s --no-verify        # one section only
```

The templates' deliberate motion trips lint warnings. Read them and fix the real ones before using `--no-verify`, and say what you left.

Engine questions: read `skills/bloodshot/SKILL.md` and `references/` inside the workspace. Search the API with `./scripts/bloodshot catalog "<thing>"`.

## Traps that cost time

- **Empty boxes instead of letters.** A font size that changes every frame fills the glyph cache. It shows only in a full render, never in stills. Draw at a few fixed sizes and scale the layer (`type_step` in the hype `scenes.blood`).
- **Always check frames pulled from the MP4**, not only stills.
- **Every new headline goes in the word list** in `main.blood`, or it is centred from an estimate and sits off.
- **Wide text gets cut:** a layer clips to the canvas before it is squeezed or scaled. Keep the unsqueezed width under 930 pt.
- **Clicks in the audio:** give every noise onset at least 2.5 ms of attack, start with 40 ms of silence, let the music tail reach the last frame.
- **Blood syntax:** `needs {…}` comes before `fails {…}`; `.clone()` a borrowed slice before storing it; no storing closures that capture; `std.sys.Fs.make_dir_all`; tail `fails` calls need an explicit `?`.
- **Huge files:** film grain bloats the MP4. Compress with
  `ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart out.mp4`

## 6. Deliver

Check, then report: it decodes fully (`ffmpeg -v error -i out.mp4 -f null -`), loudness is -14 to -15 LUFS with peak at or below -1 dBFS (`ffmpeg -i out.mp4 -af ebur128=peak=true -f null -`), and frames sampled across the whole film look right. You cannot hear it: ask the user to listen. Copy to `~/Downloads/` under a new name and never overwrite an existing video.
