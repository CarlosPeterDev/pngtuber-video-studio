# Universal Cross-Video Additions for `pngtuber-video-studio`

These topic-agnostic, style-agnostic rules apply to **any** creator making **any** PNGTuber or motion-graphics video (tutorials, explainers, science, math, history, business, coding, DIY, storytelling, or exam prep). They were kept in this additive file so none of the existing sections in the 21 KB `SKILL.md` are accidentally overwritten.

## 1. Lip-Sync & Mouth Timing Standards (Exact Engineering Rules)
- **Zero-Lag RMS Lip-Sync & Hysteresis:** Compute un-blurred per-frame RMS (1 bin per video frame at target FPS, normalized to the 95th percentile). Use dual-threshold hysteresis (`open > ~0.36`, `close < ~0.32`) targeting **~45–52% mouth-open frames**. Avoid low percentile thresholds (e.g. `p32`) or multi-frame boxcar blurs, which keep the mouth open ~70% of the time and cause sluggish closing.
- **Natural Blinks Only While Closed:** Trigger occasional 2–3 frame blinks on idle/neutral closed-mouth frames without interrupting open-mouth speech.

## 2. Quantitative Pixel-Lock Audit & Dynamic Pose Strategy
- **Quantitative Pixel-Lock Check:** Programmatically compare the lower/torso region (below the head) of every `*_closed.png` vs `*_open.png` pair before encoding. Target mean pixel diff `< 1.0` so hands, shoulders, and torsos never jump when the mouth toggles.
- **Dynamic Contextual Poses:** Avoid holding the same pose static for more than ~3 seconds. Generate a dedicated new pose pair whenever existing ones only half-fit a beat or action (e.g., demonstrating/working, asking a question, realizing/"Aha!", counting `1`–`5`, stop/warning), and exclude distracting exaggerated loops (e.g., bouncing/laughing) from instructional or focused videos.
- **Enclosed-Pocket Alpha Cleanup:** Beyond outer-border flood-fill, inspect every pose on the real target background color (especially dark backgrounds) and remove enclosed background-colored pockets trapped between bent arms/torso, fingers, or legs, softening edge halos.

## 3. Word-Level Audio Timing Verification
- **Listen to Actual Generated Audio:** Never guess timestamps for numbered items, finger counts (`1`–`5`), callouts, or slide switches from script length alone. Verify exact timestamps directly from the generated audio file (word- or phrase-level) so gestures and visuals hit right on the spoken word.
- **Slice & Reuse Without Repetition:** When revising or expanding a segment, slice out redundant older audio sections cleanly so the final video never repeats the same point twice.

## 4. Strict RTL / Multi-Script Text Box Isolation (Zero Tofu Everywhere)
- **Audit Every Text Surface:** Run the font glyph check on captions, headlines, badges, side-note boxes, and callout cards—not just bottom captions.
- **Pure-Script Rule for Single-Font RTL Renderers:** When rendering RTL text (e.g., Arabic) with a single font lacking Latin letters or symbols, enforce zero embedded Latin characters or programming symbols (`A–Z`, `#`, `%`, `*`, `_`) inside that RTL box (write spoken equivalents there and keep Latin terms/symbols in dedicated Latin/monospace panels), or split mixed text into true bidi runs with matched fonts.
- **Text-Width Fit Check:** Confirm long lines, headlines, and notes fit comfortably inside card padding with no edge clipping.

## 5. Universal Storytelling, Teaching & Grounding Standards
- **Progressive Step-by-Step Reveal:** Never dump a dense finished diagram, formula, list, or block of text all at once when walking through how it works. Build it progressively in sync with narration, explaining *what* each part does and *why* it matters (clearly distinguishing non-executed human notes/annotations from active steps).
- **Show the "Why" Visually:** Pair abstract rules with concrete step-by-step visual walkthroughs (e.g., tracing repeated operations, right vs. wrong comparisons, or cause-and-effect cards) so viewers understand the logic rather than memorizing answers.
- **Pure Result / Output Separation:** Keep any dedicated Result, Answer, or Output pane strictly limited to the **actual result/output only**. Never mix hints, arrows, parenthetical labels, or explanations inside the result pane—place explanations in a separate note or teaching card.
- **Interactive Think → Pause → Reveal Checkpoints:** For educational, tutorial, or exam-prep videos, include 2–5 short check-your-understanding questions: display the prompt with a questioning pose and a genuine thinking pause (result hidden behind `?`), then reveal the verified answer with a positive/insight pose.
- **Strict Source Fidelity:** When adapting a user-provided book, PDF, document, or curriculum, stay faithful to that source without inventing unmentioned topics or errors. If the user asks for something absent from the source, omit it and briefly note why.

## 6. Mandatory Visual QA & Efficient Rendering
- **Zoomed Face & Mouth QA Grid:** Before encoding, render a zoomed contact sheet showing **every** pose pair (`[C]` and `[O]` side by side) cropped tightly around the face on the real target background color to catch white all-teeth grins, transparent mouth holes, misalignment, or trapped white pockets.
- **Post-Encode Contact Sheet:** After encoding, extract frames directly from the final `.mp4` (never rely only on pre-render PNGs) and confirm zero square/tofu boxes across all text boxes, natural speaking mouths, accurate pointing directions, clean alpha edges, pure result/output panes, exact cue timing, and zero body jitter.
- **Quantized Static-Frame Caching:** Cache quantized static slide/background layers (e.g., progress bar quantized to ~1% steps) and bounded composited frames so long-form videos encode quickly and reproducibly.
