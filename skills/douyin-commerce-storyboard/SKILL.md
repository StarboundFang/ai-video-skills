# Douyin Commerce Storyboard & Budget Gate

A production method for AI-generated product-selling short videos
(the Douyin commerce format): write the selling script first, break
it into one shot per selling point, describe every shot in a single
machine-readable manifest, and — before any money moves — run a
dry-run budget pass that prices the whole video at draft resolution.
Generation only starts after a human has seen the estimate and
approved it.

## Step 1 — Script first, one selling point per segment

Never prompt a video model with a whole ad at once. Write the script
as a sequence of short segments, and give each segment exactly one
job:

- one selling point (heat retention, leak-proof seal, one-hand open),
  or
- one physical action that proves it (pour, shake upside down, drop
  ice in).

If a segment carries two points, split it. A segment that carries
none gets cut. Each segment becomes one shot, and each shot gets its
own generation prompt written for that segment alone — product
appearance wording stays identical across prompts so the product
does not drift between shots.

A workable segment rhythm for a 30–45 second commerce short:
hook shot (the pain, shown not said) → 3–5 proof segments, one point
each → closing shot (offer + call to action).

## Step 2 — Freeze the shots into one manifest

Collect all shots into a single `shots.json` before generating
anything. The manifest is the contract between the script and the
generator: if it is not in the manifest, it does not get generated.

Field design (one object per shot):

| Field | Meaning |
|-------|---------|
| `id` | Shot number, stable across revisions (`"s01"`, `"s02"`, …) |
| `duration_s` | Planned seconds for this shot |
| `visual` | What the frame shows, in plain language |
| `prompt` | The exact generation prompt for this shot |
| `line` | Voiceover or on-screen text carried by this shot |
| `selling_point` | The single point this shot exists to prove |
| `product_ref` | Reference image for the product in this shot |

Example (invented data, thermos bottle):

```json
{
  "video": "thermos-demo-01",
  "aspect": "9:16",
  "draft_resolution": "480p",
  "shots": [
    {
      "id": "s01",
      "duration_s": 3,
      "visual": "Morning desk, hand reaches for the bottle, steam still rising",
      "prompt": "vertical short video, close-up of a matte green thermos bottle on an office desk, a hand lifts it, gentle steam from the open lid, morning window light, photorealistic",
      "line": "昨晚倒的热水，今早还烫嘴",
      "selling_point": "12-hour heat retention",
      "product_ref": "https://example.com/refs/thermos-front.png"
    },
    {
      "id": "s02",
      "duration_s": 4,
      "visual": "Bottle shaken upside down over a notebook, not a drop escapes",
      "prompt": "vertical short video, hand shakes a sealed matte green thermos bottle upside down above an open notebook, no water leaks, photorealistic",
      "line": "放包里随便晃，一滴不漏",
      "selling_point": "leak-proof seal",
      "product_ref": "https://example.com/refs/thermos-front.png"
    }
  ]
}
```

Revise the manifest, not the generator's output. A wording fix in
`prompt` costs nothing; a regenerated shot costs money.

## Step 3 — The budget gate (hard steps, in order)

This is the part that keeps AI commerce video from quietly burning
budget. Treat it as a gate, not a suggestion:

1. **Dry-run is the default.** The generation driver starts in
   estimate-only mode. In dry-run it reads `shots.json`, counts
   shots and seconds, prices them at draft resolution (480p), and
   prints the total — it calls no API and spends nothing.
2. **Show the number before spending.** The estimate is shown to a
   human as a single figure for the whole video, per-shot breakdown
   attached. No approval, no run.
3. **Execution is an explicit switch.** Only an deliberate execute
   flag turns the driver live. A live run generates at draft
   resolution first, shot by shot, following the manifest order.
4. **Keys stay in the environment.** API keys are read from
   environment variables only — never written into the manifest, the
   script, or the repo — and are sent only to the official endpoint
   of the provider that issued them.
5. **Frame-extract QC before assembly.** After generation, pull
   still frames from every shot (ffmpeg or equivalent) and check:
   product matches the reference, the shot's one action actually
   happens, no warped text or extra objects. A failed shot is
   re-generated alone; the passing shots are not re-rolled.
6. **Upscale last.** Only after every draft shot passes QC do you
   re-generate or upscale the approved set to final resolution.
   Approval at 480p, money at full res — never the other way round.

## Failure notes

- Product drift between shots almost always means the appearance
  wording differed between prompts. Lock one appearance sentence and
  reuse it verbatim in every `prompt`.
- A cost surprise means the gate was skipped. If a run starts
  without a printed dry-run estimate, stop it; the estimate is the
  receipt that the gate worked.
- Keep the manifest with the project after delivery. It is the only
  artifact that explains why the video costs what it costs.

## Source & credit

Method distilled from a line-by-line review of
[AllenZhan0707/douyin-ai-commerce-skill](https://github.com/AllenZhan0707/douyin-ai-commerce-skill)
(MIT), in particular its manifest-driven shot pipeline and its
dry-run-by-default cost gate. This skill is an independent rewrite
in new words: no files, code, or text were copied from the original
repository.
