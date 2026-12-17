[1000419671.webm](https://github.com/user-attachments/assets/475ff9f9-58fc-469a-85e7-7394f098879c)
<div align="center">

# 🎬 PNGTuber Video Studio

**Turn any photo into a reusable 30+ GIF cartoon character library and produce studio-grade Shorts, Reels, TikToks, and YouTube explainers — straight inside Gemini.**

[![Gemini Skill](https://img.shields.io/badge/Gemini-Skill-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://github.com/CarlosPeterDev/pngtuber-video-studio)
[![Starter Library](https://img.shields.io/badge/GIF%20Marketplace-30%2B%20Poses-FF6B35?style=for-the-badge)](#the-30-gif-full-body-starter-marketplace)
[![Audio Spec](https://img.shields.io/badge/Audio--14%20LUFS-10C997?style=for-the-badge)](#whats-inside-the-studio)
[![Formats](https://img.shields.io/badge/Formats-9%3A16%20%7C%2016%3A9%20%7C%201%3A1%20%7C%204%3A5-8B5CF6?style=for-the-badge)](#aspect-aware-safe-zones--ui-system)

<br />

<!-- Replace the placeholder below with your Google Drive share link once ready -->
> 🔗 **Direct Add to Gemini (Google Drive Skill Link):** *Coming right up — drop your Drive share link here to save this skill in one click.*

</div>

---

## 🎥 Showcase Result

> **Demo:** *"Why Are Airplane Windows Round?"* — warm editorial parchment theme (`AVIATION ARCHIVE · ISSUE 1954`), animated water-tank pressure counter (`407 → 2,189 → 3,060`), unboxed orange-accent captions, and edge-cropped waist-up PNGTuber narration (`43.8s`).

<!-- Upload 1000419669.mp4 by dragging and dropping it directly into GitHub's README editor so GitHub renders an inline video player here! -->
<p align="center">
  <em>🎬 Drag &amp; drop <code>1000419669.mp4</code> into this section via GitHub's web editor to display the playable showcase video inline.</em>
</p>

---

## ✨ Why This Skill Exists

Most AI video workflows give you random stock clips, jittery characters, frozen mouths, or ugly box captions. **PNGTuber Video Studio** turns your AI agent into an autonomous **character animator, motion-graphics designer, UI engineer, and video editor**:

- **Zero-friction first run:** Automatically checks if Google Drive is connected (and explains *why* it's needed), then asks a quick batch of onboarding preferences and saves them to persistent memory so you're **never asked again**.
- **A growing 30+ GIF character marketplace:** Stores complete full-body (head-to-shoes) poses in your Google Drive — and automatically crops waist-up / edge-cropped inside the video for natural creator framing.
- **Universal syllable-rate lip-sync:** Every single dialogue pose gets its own matching open/closed mouth frames driven directly by your voiceover's audio RMS peaks (4–6 Hz). No frozen mouths, no cross-pose crop-paste glitches.
- **Strict directional pointing:** Character on the left points right/up-right. Right points left/up-left. Bottom points up. Top peeks point down. Never points at empty space, and never blindly mirrors chest logos.
- **Real motion graphics & code-driven UI:** Frosted-glass Bento cards, Vox-style highlighter sweeps, progressive trim-path lines, Ken Burns parallax push-ins, clamped counters, film grain, vignette, and synthesized WAV SFX normalized to **-14 LUFS**.
- **Multi-aspect & multi-script ready:** Built-in safe-zone math for `9:16`, `16:9`, `1:1`, and `4:5` plus **RTL / Arabic & CJK text shaping**.
- **Watch-and-compare QA loop:** Runs pre-render Python assertions, checks key-frame stills, watches the finished MP4, and auto-fixes defects before handing it over.

---

## 🧠 How It Works (End-to-End Pipeline)

```mermaid
flowchart TD
    A["Phase 0: Pre-Flight"] --> B{"Google Drive Connected?"}
    B -- No --> B1["Ask user to connect Drive\n(explains 30+ GIF library)"]
    B -- Yes --> C{"Saved Preferences\nin Memory?"}
    C -- No --> C1["Ask 1-time onboarding:\naspect ratio, captions, voice,\nmusic/SFX, visual theme"]
    C1 --> C2["Save to persistent memory\n(never re-ask on future chats)"]
    C -- Yes --> D["Phase 1: Drive GIF Marketplace"]
    C2 --> D
    D --> E["Verify 30+ full-body talking GIFs\n(generate missing poses + mouth pairs)"]
    E --> F["Phase 2: Audio-Driven Lip-Sync\nscripts/animate_character.py"]
    F --> G["Phase 3: Motion Graphics & Bento UI\nscripts/motion_kit.py + assertions"]
    G --> H["Phase 4: Key-Frame Still Check\n+ Watch-and-Compare QA Loop"]
    H --> I["✅ Final MP4 + Updated Drive Library"]
```

---

## 🎭 The 30-GIF Full-Body Starter Marketplace

Every first-time user starts with **at least 30 verified full-body talking GIFs** stored in Google Drive (`Character Animation Library`). Whenever a future video needs a new gesture or pointing angle, the studio generates it, QA-checks it, and adds it to your library forever.

| Category | Count | Starter Poses |
| :--- | :---: | :--- |
| **Core Talking & Presenting** | **7** | `talk_normal_standing`, `talk_explain_both_hands`, `talk_energetic_excited`, `talk_calm_serious`, `talk_wave_intro`, `talk_counting_fingers`, `idle_blink_only` |
| **Directional Pointing** | **6** | `point_right_talking`, `point_left_talking`, `point_up_talking`, `point_up_right_talking`, `point_up_left_talking`, `point_down_talking` |
| **Thinking & Analytical** | **6** | `think_chin_scratch_talking`, `think_deep_elbow_chest_talking`, `think_confused_talking`, `think_lightbulb_aha_talking`, `think_skeptical_talking`, `think_shrug_talking` |
| **Reactions & Emotions** | **7** | `react_amazed_talking`, `react_shocked_talking`, `react_solemn_sad_talking`, `react_laugh_happy_talking`, `react_victory_fists_talking`, `react_thumbs_up_talking`, `react_facepalm_talking` |
| **Edge-Peek & Dynamic** | **4** | `peek_left_edge_talk`, `peek_right_edge_talk`, `peek_top_upside_down_talk`, `action_clapping_talk` |

---

## 🛠️ What's Inside the Studio

| File | Purpose |
| :--- | :--- |
| [`SKILL.md`](./SKILL.md) | Complete autonomous workflow: Phase 0 onboarding & Drive check, 30-GIF marketplace spec, pointing rules, safe zones, RTL/multi-script rules, pre-render assertions, and QA loop. |
| [`scripts/animate_character.py`](./scripts/animate_character.py) | Single-component alpha cleanup (`clean_alpha_islands`), base-foot alignment, jitter-free 24/30 FPS GIF assembly, and syllable-rate WAV RMS lip-sync. |
| [`scripts/motion_kit.py`](./scripts/motion_kit.py) | Aspect-aware `get_safe_zone()`, Arabic/RTL `shape_text_for_render()`, clamped easing & springs, `ken_burns_crop()`, frosted-glass `draw_glass_card()`, Vox highlighter sweeps, grain/vignette, synthesized 16-bit WAV SFX kit, and `-14 LUFS` FFmpeg loudnorm filter. |

### Aspect-Aware Safe Zones & UI System

| Format | Dimensions | Safe Area | Min Headline |
| :--- | :---: | :--- | :---: |
| **Shorts / Reels / TikTok (`9:16`)** | `1080 × 1920` | Top `200px` & bottom `300px` clear | `56px` |
| **YouTube Landscape (`16:9`)** | `1920 × 1080` | `96px` outer margin, bottom `120px` clear | `48px` |
| **Square (`1:1`)** | `1080 × 1080` | `72px` side, `90px` top, `120px` bottom clear | `48px` |
| **Portrait Feed (`4:5`)** | `1080 × 1350` | `72px` side, `90px` top, `120px` bottom clear | `48px` |

---

## 🚀 How to Add This Skill to Gemini

### Option 1: Add via Google Drive Share Link *(Recommended — Fastest)*
1. Click the **Direct Add to Gemini** link at the top of this README (added once the Drive share link is live).
2. Save the skill into your Gemini **Skills Manager**.
3. Make sure **Google Drive** is connected in your Gemini settings.

### Option 2: Manual Install from This Repository
1. Download `SKILL.md`, `scripts/animate_character.py`, and `scripts/motion_kit.py` into a folder named `pngtuber-video-studio/`.
2. Open **Gemini → Skills Manager → Create / Import Skill** and upload the folder (keeping the `scripts/` subfolder intact).
3. Ensure the skill is enabled.

---

## 💬 Quick-Start Prompts

Try mentioning `@pngtuber-video-studio` in a new chat:

- **First-time setup:**
  > *Use `@pngtuber-video-studio` to make a 45-second Short explaining why airplane windows are round. Walk me through connecting Drive and my video preferences first.*
- **Next video (reuses your saved Drive GIFs & preferences automatically):**
  > *Use `@pngtuber-video-studio` to make a 40-second explainer about how noise-canceling headphones work.*
- **One-off preference override:**
  > *Use `@pngtuber-video-studio` to make a 16:9 YouTube explainer on quantum tunneling — turn captions ON for this video.*

---

<div align="center">
  <sub>Built by <a href="https://github.com/CarlosPeterDev">@CarlosPeterDev</a> · Crafted for first-try-ready AI video creation</sub>
</div>
