---
name: pngtuber-video-studio
description: Complete self-contained end-to-end PNGTuber, motion-graphics, UI design, and montage video studio (Task Mode only). Checks Google Drive connection and runs first-time onboarding preferences (saved to persistent memory), builds a reusable 30-GIF full-body Google Drive marketplace (30 minimum, growing over time with verified talking mouths) from a user's photo, and produces pro 9:16 Shorts/Reels/TikToks, 16:9 YouTube explainers, or 1:1/4:5 posts with character-matched voice selection, directional pointing accuracy, syllable-rate lip-sync, programmatic font glyph audits, RTL/multi-script text shaping, frosted-glass Bento UI, Vox-style motion moves, synthesized SFX, -14 LUFS audio, aspect-aware safe zones, and mandatory watch-and-compare QA before delivery.
---
# PNGTuber Video Studio — Self-Contained Pro Edition

> **Important Requirement — Gemini Task Mode Only (NOT Chat Mode):** This skill requires **Gemini Task Mode** because it needs Google Drive access (to store/reuse the 30+ GIF character marketplace) and the Python/FFmpeg sandbox (to align poses, audit font glyphs, synthesize SFX, render motion graphics, and run QA). If the user is in standard Chat Mode without Drive or sandbox execution, tell them immediately to switch to **Task Mode**.

Produce complete, first-try-ready PNGTuber and motion-graphics videos from start to finish: verify Google Drive & run one-time onboarding preferences, build and grow a **30+ GIF full-body character marketplace** in Google Drive, match the voice to the character (letting the user change it anytime), watch the reference Short to calibrate framing and pacing, enforce **accurate directional pointing**, run a **programmatic font glyph audit (zero tofu boxes)**, design clean frosted-glass Bento UI within aspect-aware safe zones, support multi-script/RTL text, animate real motion graphics, synthesize SFX + normalize audio to `-14 LUFS`, and run a mandatory watch-and-compare QA loop before delivering.

**Mandatory Style & Pacing Reference:** Before storyboarding or rendering, call `google:load_video` on `https://youtube.com/shorts/x0ntIFWUX8Y?si=8RJHbU5HM3xQALlt` (`include_frames=true, fps=1`) to calibrate character size, edge-cropped waist-up framing, steady per-scene placement, hand expressiveness, unboxed captions, and visual variety. (If `google:load_video` is unavailable in the runtime, follow the numeric framing/pacing specs in Phases 2–3 below.)

## When to Use

- The user wants to create or edit a YouTube Short, Reel, TikTok, 16:9 explainer, or 1:1/4:5 social video featuring a 2D PNGTuber character based on their photo.
- The user wants to build or expand a reusable 30+ GIF Google Drive character library ("GIF marketplace").
- The user asks for pro motion-graphics editing, frosted-glass Bento UI, Vox-style highlights/annotations, RTL/Arabic captions, or fixing lip-sync/pointing/font/voice/vibration/staging in a video.

## Phase 0: First-Time Pre-Flight (Drive Check & Persistent Onboarding)

Run this phase **first** on every new task before asking for photos or generating assets.

### Step 0.1: Verify Google Drive Connection & Task Mode
Call `drive:search_files` (searching for `mimeType = 'application/vnd.google-apps.folder' and title contains 'Character Animation'`).
- **If Google Drive is NOT connected, unauthorized, or Drive tools are missing/failing with a connection error:** **Pause immediately** and ask the user to confirm they are in **Gemini Task Mode** and connect Google Drive to Gemini first. Clearly explain **why**: Google Drive stores their reusable **30+ full-body character GIF marketplace** (plus source PNGs), so future videos can reuse and expand the exact same character without regenerating poses every time. Do NOT proceed with building a one-off local library until Drive is connected or the user explicitly opts out.
- **If Google Drive IS connected:** Continue to Step 0.2.

### Step 0.2: First-Time Onboarding Questions (Saved to Persistent Memory)
Check persistent memory (`memory_search` / `memory_view` for `workflows/pngtuber_video_studio` or existing video preferences).
- **If NO saved preferences exist (first-time user):** Ask **one concise, friendly set of onboarding questions** (prefer `ask_question` for bounded choices, or a tight numbered list) covering any details not already stated in the user's prompt:
  1. **Format & aspect ratio:** `9:16` (Shorts / Reels / TikTok), `16:9` (YouTube landscape), `1:1` (Square), or `4:5` (Feed).
  2. **Captions:** On or Off — and if On, style (unboxed bold kinetic captions with accent highlight, or minimalist subtitle bar).
  3. **Voice & language:** Preferred narration language and voice style/pace (or uploading their own voiceover).
  4. **Music & SFX:** Background music On/Off (and mood), UI/transition SFX On/Off.
  5. **Default visual style:** e.g., clean modern dark-slate, warm editorial parchment, bright playful pop, or adapt per topic.
- **Persist immediately:** Once the user answers, save their defaults via `memory_save` (`memory_id: "workflows/pngtuber_video_studio"`), storing only benign production preferences.
- **On ALL future chats:** Silently apply the saved preferences **without re-asking**. Only override a saved setting when the user explicitly requests a change in that chat (e.g., *"add captions to this video"* when their default is Off). When they do override something, apply it right away without friction; update the saved memory only if they ask to make it their new default.

## Phase 1: The 30-GIF Full-Body Starter Marketplace (Minimum 30 Required)

Never call `video_generation` tools. Using the Google Drive search result from Phase 0:

- **If `Character Animation Library` is not found** (first-time user): Ask the user to upload a clear photo if none is attached. Generate `pose_01_idle.png` (**complete full-body** head-to-shoes, 2D cartoon-anime, thick black outlines, flat cel-shading, closed mouth, transparent background, `aspect_ratio: "3:4"`) via `image_gen:generate_image`, then build the **30 Starting Full-Body Talking GIFs** below before finishing setup. **Every single dialogue GIF MUST have verified open+closed mouth variants.**
- **If found with fewer than 30 GIFs**: Immediately generate the missing poses from the 30-GIF list below until the library holds **at least 30 verified talking GIFs** in Drive, AND verify mouth movement on existing GIFs (if any Drive GIF—including emotional poses like `react_solemn_sad_talking` or `think_deep_elbow_chest_talking`—has a frozen mouth, regenerate its open/closed pair and re-upload).
- **Organic expansion over time**: Whenever a future video beat needs an emotion, gesture, or pointing direction not yet in Drive (or only partially suitable), generate that new full-body pose + mouth variants from `pose_01_idle.png`, animate and QA-check it, and upload both PNGs and GIF to Drive so the marketplace keeps growing forever.

### The 30 Starting Full-Body Talking GIFs (ALL Dialogue Poses Must Talk)

1. **Core Talking & Presenting (7 GIFs):**
   1. `talk_normal_standing` - relaxed friendly talking, subtle open palm
   2. `talk_explain_both_hands` - both hands gesturing in front of chest
   3. `talk_energetic_excited` - upbeat talking, wider expressive hands
   4. `talk_calm_serious` - grounded, calm serious explanation
   5. `talk_wave_intro` - right hand waving greeting while talking
   6. `talk_counting_fingers` - holding up fingers while listing points
   7. `idle_blink_only` - relaxed closed-mouth idle with blink (for pauses ONLY, never during narration)

2. **Directional Pointing (6 GIFs — MUST Match Screen Position!):**
   8. `point_right_talking` - pointing clearly to the **right** (use when character is on LEFT)
   9. `point_left_talking` - pointing clearly to the **left** (use when character is on RIGHT)
   10. `point_up_talking` - pointing straight **up** (use when character is at BOTTOM below visual)
   11. `point_up_right_talking` - pointing diagonally **up-right** (bottom-left -> center/top-right)
   12. `point_up_left_talking` - pointing diagonally **up-left** (bottom-right -> center/top-left)
   13. `point_down_talking` - pointing **down** (top peek pointing at card below)

3. **Thinking, Analytical & Questioning (6 GIFs):**
   14. `think_chin_scratch_talking` - hand on chin, analytical questioning
   15. `think_deep_elbow_chest_talking` - arm across chest, elbow resting on forearm, cheek/head resting on hand
   16. `think_confused_talking` - puzzled head tilt, eyebrows raised
   17. `think_lightbulb_aha_talking` - finger raised, "aha!" breakthrough smile
   18. `think_skeptical_talking` - one raised eyebrow, doubting smirk
   19. `think_shrug_talking` - both palms up shrugging ("maybe / who knows?")

4. **Reactions & Emotions (7 GIFs):**
   20. `react_amazed_talking` - eyes wide, delighted amazed expression while talking
   21. `react_shocked_talking` - hands near face, genuinely shocked (use sparingly, max 1-2x/video)
   22. `react_solemn_sad_talking` - respectful serious/sad expression (for tragedies/losses)
   23. `react_laugh_happy_talking` - joyful laughing/smiling explanation
   24. `react_victory_fists_talking` - celebratory fists up while talking
   25. `react_thumbs_up_talking` - approving thumbs-up while talking
   26. `react_facepalm_talking` - hand on forehead reacting to a mistake

5. **Edge-Peek & Dynamic Framing (4 GIFs):**
   27. `peek_left_edge_talk` - angled upper-body lean from left edge pointing/talking right
   28. `peek_right_edge_talk` - angled upper-body lean from right edge pointing/talking left
   29. `peek_top_upside_down_talk` - upside-down/tilted corner peek talking (verified mouth pair!)
   30. `action_clapping_talk` - clapping hands excitedly while talking

## Phase 2: Character-Matched Voice Selection, Lip-Sync & Zero-Jitter Animation

1. **Character-Matched Voice Selection (Do NOT Default Blindly to Deep Voices):**
   - Match the narration voice to the character's apparent age, gender, and personality—never blindly default to a deep adult man's voice (like `Charon`) for a boy, teenager, or softer/younger character.
     - Young/soft boy or upbeat teen male: choose a lighter, youthful voice (e.g., `Puck` or `Zephyr`) with style direction specifying a soft, youthful, friendly tone.
     - Young/bright female: choose `Leda` or `Aoede`.
     - Authoritative/mature narrator: choose `Charon` or `Orus`.
   - **Always tell the user which voice was chosen and explicitly remind them they can ask to change the voice if needed.**
2. **Full-body saved in Drive, edge-cropped in video**: Keep complete head-to-shoes body in every Drive PNG/GIF. Inside the video, scale large (~45-60% visible height for 9:16, ~55-75% for 16:9) so the lower body naturally extends off the bottom/side/top edge.
3. **Every dialogue pose needs its own clean mouth variants (NEVER crop-paste across poses)**: Always generate matching open-mouth (and blink) variants via `image_gen:generate_image` using that exact pose PNG as `image_references`, editing *only* the mouth. **Prompt explicitly for a normal speaking mouth (small clean dark interior with subtle upper teeth/tongue)—NEVER a wide all-teeth grin on normal talking poses.** Never crop-paste a mouth/nose from another pose.
4. **Syllable-rate audio-driven lip-sync**: Drive mouth open/closed frames from short-time RMS peaks/dips of the 16-bit PCM WAV voiceover at natural speech speed (4-6 Hz). Never leave any speaking pose stuck open, stuck closed, or lagging behind speech.
5. **Zero vibration & FPS lock**: Disable continuous per-frame sinusoidal bounce, squash-and-stretch, rotation jitter, and rapid full-body pose strobing (`i % 6 < 4`). Hold body at 0 px jitter and match the video FPS (**24 FPS** or **30 FPS**).
6. **Single-component alpha cleanup**: Keep only the largest connected alpha component so floating black discs or smudges cannot survive.

## Phase 3: Directional Pointing, Pro UI System & Motion-Graphics Craft

### A. Directional Pointing Accuracy Rule (STRICT)
Never let the character point away from the subject or toward empty space:
- Character on **left side / left edge** -> MUST use `point_right` or `point_up_right` (pointing **toward** the center/right visual).
- Character on **right side / right edge** -> MUST use `point_left` or `point_up_left` (pointing **toward** the center/left visual).
- Character at **bottom center** -> MUST use `point_up` (pointing **up** toward the visual).
- Character at **top edge** -> MUST use `point_down` (pointing **down** toward the visual).
- **Do NOT blindly mirror** poses with chest text/logos (like `</>`)—generate the opposite-direction pose and upload it to Drive.

### B. Code-Driven UI, Aspect-Aware Safe Zones, Multi-Script Typography & Font Glyph Audit
- **`9:16` (1080×1920 Shorts/Reels/TikTok):** Central `1080×1420` safe zone — keep **top `200px`** clear of status/search chrome and **bottom `300px`** clear of buttons/descriptions. Bold headline/caption floor **`>= 56px`** (or cleanly fitted `>= 44px` for long RTL phrases).
- **`16:9` (1920×1080 YouTube landscape):** Keep `96px` outer margin clear and bottom `120px` clear for player controls; headline floor **`>= 48px`**, captions **`>= 42px`**.
- **`1:1` (1080×1080) & `4:5` (1080×1350):** Keep `72px` side margin, `90px` top, `120px` bottom clear; headline floor **`>= 48px`**.
- **Mandatory Programmatic Font & Glyph Audit (Zero Tofu/Square Boxes):** Before rendering ANY frames, verify **every single character** of every caption, headline, and badge against the actual font file's `cmap` using `fontTools.ttLib.TTFont(font_path).getBestCmap()`.
  - Watch out for punctuation (`.`, `!`, `—`, `•`) and mixed Latin/Arabic text! For example, `NotoKufiArabic-Bold.ttf` lacks ASCII `.` (`0x2e`), `!`, `—`, and Latin letters, causing square tofu boxes (`□`).
  - Prefer fonts with complete glyph coverage (e.g., `NotoSansArabic-Bold.ttf` for Arabic captions/text, `DejaVuSans-Bold.ttf` for Latin lines) and **assert zero missing glyphs** before encoding the video.
- **RTL / Arabic & CJK Text Shaping:** Always route Arabic/Hebrew text through Pillow `libraqm` (`direction="rtl"`) or `shape_text_for_render(text)` (`arabic_reshaper` + `python-bidi` when installed). Never stretch text inside `scaleX`.
- **Caption Toggle Respect:** Render captions **only** when captions are enabled in the user's saved preferences or current prompt. When enabled, use unboxed/clean bold kinetic captions with the video's **one hero accent color** (never dull static boxes).
- **Clean Modern UI:** Mix asymmetric Bento layouts, soft frosted-glass cards, generous negative space, and **one consistent hero accent color** per video. Avoid heavy blueprint/grid clutter unless explicitly requested.
- **No Text Collisions:** Ordinary readable text must never overlap badges, charts, or the character's head/hands.

### C. Real Motion-Graphics Moves & Retention Rhythm
- **0-3s Tension Hook:** Open mid-problem or with visual proof; move something within the first **15 frames (0.5s)**, and introduce a new visual element/crop/annotation at least every **90 frames (~3s)**.
- **Seamless Loop Ending (for Shorts/Reels/TikTok):** Craft the final sentence to flow naturally back into the opening line.
- **Vox-Style Moves:** Slow parallax push-ins, multi-shot cropping from 1 high-res image, progressive highlighter sweeps, animated annotation lines, clamped counters/bars, and subtle vignette.
- **Sound Design & `-14 LUFS` Loudness:** Synthesize deterministic 16-bit WAV SFX (`pop`, `whoosh`, `thump`, `marker`) synced to motion hits (if SFX enabled), duck background music under speech (if music enabled), and normalize master audio to **`-14 LUFS / -1.0 dBTP`** via FFmpeg `loudnorm=I=-14.0:TP=-1.0:LRA=11.0`.

### D. Mandatory Pre-Render Assertions
Run in Python before rendering:
- `assert_zero_missing_glyphs(font_path, strings)` (programmatic `fontTools` cmap audit on every caption/badge/title).
- `assert all((end - start) <= 2.5 for pose, start, end in character_beats)` (lively hand/pose switches every 1.5-2.5s).
- `assert all(pose != "idle_blink_only" for pose, start, end in character_beats)` (no static idle during narration).
- `assert all(has_open_and_closed_mouth(pose) for pose, _, _ in character_beats)` (verified mouth pair on every speaking pose).
- `assert max_count_per_reaction(character_beats) <= 2` (no reaction spamming like `shocked`).
- `assert pointing_direction_matches_target(pose, char_pos, target_pos)` (never point away from the visual).

## Embedded Python Reference Helpers (Self-Contained — No External Files Required)

```python
import math, os, random, struct, wave
from collections import deque
from PIL import Image, ImageDraw, ImageFilter

def assert_zero_missing_glyphs(font_path, strings):
    from fontTools.ttLib import TTFont
    cmap = set(TTFont(font_path).getBestCmap().keys())
    for s in strings:
        miss = sorted(set((ch, hex(ord(ch))) for ch in s if ord(ch) not in cmap))
        assert not miss, f"Missing glyphs in {os.path.basename(font_path)} for {s!r}: {miss}"

def clean_alpha_islands(im):
    w, h = im.size
    alpha = im.getchannel("A")
    px = alpha.load()
    visited = bytearray(w * h)
    largest = []
    for y in range(h):
        for x in range(w):
            idx = y * w + x
            if visited[idx] or px[x, y] < 32:
                continue
            comp, q = [], deque([(x, y)])
            visited[idx] = 1
            while q:
                cx, cy = q.popleft()
                comp.append((cx, cy))
                for nx, ny in ((cx-1, cy), (cx+1, cy), (cx, cy-1), (cx, cy+1)):
                    if 0 <= nx < w and 0 <= ny < h:
                        nidx = ny * w + nx
                        if not visited[nidx] and px[nx, ny] >= 32:
                            visited[nidx] = 1
                            q.append((nx, ny))
            if len(comp) > len(largest):
                largest = comp
    cleaned = Image.new("L", (w, h), 0)
    cpx = cleaned.load()
    for cx, cy in largest:
        cpx[cx, cy] = px[cx, cy]
    out = im.copy()
    out.putalpha(cleaned)
    return out

def compute_audio_rms_per_frame(wav_path, fps=24, silence_thresh=0.015):
    with wave.open(wav_path, "rb") as wf:
        sr, ch, sw, nf = wf.getframerate(), wf.getnchannels(), wf.getsampwidth(), wf.getnframes()
        raw = wf.readframes(nf)
    samples = struct.unpack(f"<{len(raw)//2}h", raw)
    if ch > 1:
        samples = samples[::ch]
    step = max(1, int(round(sr / fps)))
    rms = [math.sqrt(sum((s/32768.0)**2 for s in samples[i:i+step])/max(1, len(samples[i:i+step])))
           for i in range(0, len(samples), step)]
    speaking = []
    for i, r in enumerate(rms):
        if r < silence_thresh:
            speaking.append(False); continue
        avg = sum(rms[max(0, i-2):min(len(rms), i+3)]) / max(1, len(rms[max(0, i-2):min(len(rms), i+3)]))
        peak = r >= avg * 0.90
        speaking.append(False if (peak and len(speaking) >= 3 and all(speaking[-3:])) else peak)
    return speaking

def clamp(v, lo=0.0, hi=1.0): return max(lo, min(hi, v))
def ease_out_cubic(t): t = clamp(t); return 1.0 - (1.0 - t) ** 3

def get_safe_zone(width, height):
    ratio = width / float(max(1, height))
    if ratio < 0.7:  # 9:16
        return (int(width*0.05), int(height*200/1920), int(width*0.95), int(height*(1-300/1920)))
    if ratio > 1.4:  # 16:9
        return (int(width*0.05), int(height*0.06), int(width*0.95), int(height*0.89))
    return (int(width*0.065), int(height*0.07), int(width*0.935), int(height*0.905))

def ffmpeg_loudnorm_filter(i=-14.0, tp=-1.0, lra=11.0):
    return f"loudnorm=I={i}:TP={tp}:LRA={lra}"
```

## Phase 4: Key-Frame Still Check & Watch-and-Compare Self-QA

1. **Key-Frame Still Check First:** Render 3-4 still frames at key beats *before* rendering the full MP4 to verify safe zones, typography/RTL shaping, **zero square/tofu boxes (`□`)**, clean UI contrast, clamped counters, caption toggle, and pointing directions.
2. **Watch Your Rendered MP4:** Call `google:load_video` (`include_frames=true, fps=2`) AND inspect a contact sheet (`ffmpeg` + `view_file`):
   - Active syllable-rate lip-sync on *every* pose with **natural speaking open mouths (no all-teeth grins)** and zero reaction spamming.
   - **Zero tofu/square boxes** across all captions, badges, and headlines.
   - Directional pointing ALWAYS aims at the subject/card.
   - Edge-cropped waist-up scale, steady per-scene anchor, zero text/chart collisions, aspect-aware safe zones respected.
   - Zero face glitches, zero floating blobs, zero body jitter, SFX synced, `-14 LUFS` loudness verified.
3. **Auto-fix & re-render without sending flawed drafts:** Fix any failure and re-verify before delivering the final MP4 and updated Google Drive library link.

## Silent Traps Checklist

- Blindly picking deep adult `Charon` for a young boy/teen character (match voice to character and let the user change it anytime).
- Generating wide all-teeth grins for open-mouth talking variants instead of normal speaking mouths.
- Skipping `assert_zero_missing_glyphs()` and shipping square tofu boxes (e.g., `.` missing from `NotoKufiArabic-Bold.ttf`).
- Blindly mirroring poses that have chest text/logos (`</>`).
- Forgetting `-y` overwrite on re-renders and checking a stale MP4.
