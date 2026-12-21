# Muse Video 2 Playbook: Five Modes + the Single-Shot Prompt Formula

Sources: hands-on guide at musevideo2.app ("how-to-use-muse-video-2", a
third-party reseller's field test, not official documentation),
cross-checked against two 2026-12-19 prompting guides (tryvideotoprompt,
imagesart). Prices below are the upstream developer rates as reported by
those sources — verify against your own quota before generating, and run
one small sample before any batch.

## The five modes

1. **Text-to-video**: pure text generation. Sweet spot is ~10 seconds;
   past ~20 seconds cuts start jumping. 720p only. On-screen text renders
   badly — always overlay text programmatically in post.
2. **Image-to-video**: the image *is* the first frame; there is no
   end-frame option. The prompt describes only what happens next (the
   change), never what the image already shows.
3. **Reference-to-video**: reference images/audio are cited by number
   (@Image1, @Audio1); state each reference's job individually. Audio
   cannot go in alone — pair it with at least one image.
4. **Edit video**: the instruction must say both what changes *and* what
   stays the same. Billed on input + output (third-party test: a 10s edit
   ≈ $1.60 vs ≈ $0.80 to generate). Edit one shot instead of regenerating
   the whole segment.
5. **Extend video**: continues seamlessly from the last frame; the
   original clip's length is billed too (extending a 10s clip by 5s
   ≈ $1.20). No need to extract the tail frame as a new first frame.

Cost rule of thumb (upstream rate $0.08/s, as reported): generation =
seconds × 0.08; edit = (input + output seconds) × 0.08; extend =
(original + extension seconds) × 0.08.

## The single-shot prompt formula (one paragraph, fixed order)

Subject & scene → actions in the order they happen (one verb per beat) →
shot size & camera move → light & style → sound & dialogue → timing &
ending.

- The model reads a prompt as one continuous shot; slicing it into
  per-second timecodes fights itself. ~10 seconds per segment is best.
- Dialogue goes in quotes, appears exactly once, and sits right next to
  its speaker. Speech runs at roughly 2–3 words per second.
- The model always produces sound: for silence, write "no speech / no
  music" explicitly.
- Image-to-video prompts describe change only — never re-describe what
  is already in the frame.

## Working rules distilled from production use

- Long pieces are still generated in segments and concatenated; prefer
  Extend at a segment tail instead of regenerating.
- Before spending on a batch, generate one short sample and frame-check
  it (sampled contact sheets catch face drift and seam breaks early).
- Fix one dimension per rework round: compare the same-second frame of
  the take against the reference, change only what drifted.
