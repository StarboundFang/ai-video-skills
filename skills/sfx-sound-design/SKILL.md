# SFX Sound Design for Short Video

How to add sound effects to AI-generated short videos — talking-head,
digital-human, product and story clips — so the effects sharpen the
picture instead of burying the voice. Built around the metadata-driven
workflow of the open [sfx-kit](https://github.com/wyzowl/sfx-kit)
library by Wyzowl (320 CC0 sounds, 48kHz/24-bit WAV, 28 categories,
no attribution required); the selection and mixing method below works
with any SFX library that ships per-sound metadata.

## Pick sounds from data, never from filenames

1. List what each shot actually needs, by event: transition whoosh,
   text pop-in, object appear/disappear, click, ambient foley, riser
   into a reveal. If a shot has no event, it needs no sound.
2. Filter candidates in the library's machine-readable catalogue
   (`sounds.json` in sfx-kit) by `tags` and `use_for` — what the sound
   is *for* — not by how its filename sounds.
3. Read `avoid_for` first and drop anything it rules out for this
   shot. The most common trap is an effect the metadata explicitly
   says not to lay over speech.

## Sync to the event frame, not the file head

Every catalogue entry carries a sync point (`sync.at`, the second
inside the file where the hit lands, and `sync.how`, how to align it).
Offset the file so `sync.at` lands exactly on the frame where the
visual event happens. Aligning the file's start to the event makes
almost every effect feel late.

## Mixing rules

- Voice always wins. Under narration or on-camera speech, duck
  effects low (the library guide's per-category levels are the
  reference; around -12 dB under the voice is a safe starting point)
  and never let an effect mask a syllable.
- One effect at a time per event. Stacking two whooshes reads as
  noise, not emphasis.
- ffmpeg pattern for one placed effect:

```bash
ffmpeg -i video.mp4 -i sfx.wav -filter_complex \
  "[1:a]adelay=<event_ms>|<event_ms>,volume=0.5[sfx];[0:a][sfx]amix=inputs=2:duration=first[a]" \
  -map 0:v -map "[a]" out.mp4
```

  For several effects, give each its own `adelay` + `volume`, then
  mix them in one by one.
- After mixing, listen to the whole video once, start to finish:
  no effect over speech, no clipping, no effect that arrives before
  its picture.

## Restraint is the discipline

- Sound effects are seasoning, not the dish. A ~25-second short
  usually needs 2–5 placements; when in doubt, leave it out.
- Keep a consistent sound language per series: log the sound IDs you
  used for a project and reuse the same set, so episodes sound like
  one show.
- Never modify the library files themselves; copy what you use into
  the project.

## Source & credit

Method distilled from production use of
[wyzowl/sfx-kit](https://github.com/wyzowl/sfx-kit) (CC0). The
library's own `GUIDE.md` and `catalogue.md` are the reference when a
category choice is unclear.
