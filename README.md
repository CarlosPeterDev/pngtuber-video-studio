<div align="center">

# 🎬 PNGTuber Video Studio

**Turn any photo into a reusable 30+ GIF character library and produce studio-grade Shorts, Reels, TikToks, and YouTube explainers — straight inside Gemini Task Mode.**

<br />

<a href="https://gemini.google.com/customize/skills/d/19EupNvm_A9aO_GxdrBkUquVqwCiJpPFm?usp=sharing">
  <img src="https://img.shields.io/badge/✨_ADD_SKILL_TO_GEMINI-ONE--CLICK_INSTALL-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Add Skill to Gemini" height="38" />
</a>

<br /><br />

![Mode](https://img.shields.io/badge/Requires-Gemini%20Task%20Mode%20ONLY-E11D48?style=flat-square)
![GIF Marketplace](https://img.shields.io/badge/GIF%20Marketplace-30%2B%20Full--Body%20Poses-FF6B35?style=flat-square)
![Self-Contained](https://img.shields.io/badge/SKILL.md-100%25%20Self--Contained-10C997?style=flat-square)
![Audio](https://img.shields.io/badge/Audio--14%20LUFS-0EA5E9?style=flat-square)
![Formats](https://img.shields.io/badge/Formats-9%3A16%20%7C%2016%3A9%20%7C%201%3A1%20%7C%204%3A5-8B5CF6?style=flat-square)

</div>

> **⚠️ Requires Gemini Task Mode Only (NOT Chat Mode)**
> Switch Gemini to **Task Mode** before using this skill. Task Mode unlocks **Google Drive** (to store your reusable 30+ GIF library) and the **execution sandbox** (to align poses, synthesize SFX, render motion graphics, and run QA).

## ⚡ Quick Start (Add → Use → Try)

1. **Add the skill:** Click **[Add Skill to Gemini](https://gemini.google.com/customize/skills/d/19EupNvm_A9aO_GxdrBkUquVqwCiJpPFm?usp=sharing)** and hit **Save**.
2. **Switch to Task Mode:** Make sure you're in **Gemini Task Mode** (not Chat Mode) with **Google Drive** connected.
3. **Try a prompt right now:**
   - **First video ever** *(auto-checks Drive & asks your 1-time preferences)*:
     > `Use @pngtuber-video-studio to create a 45-second Short explaining why airplane windows are round.`
   - **Next video** *(silently reuses your saved Drive GIFs & preferences)*:
     > `Use @pngtuber-video-studio to make a 40-second explainer on how noise-canceling headphones work.`
   - **One-off tweak** *(override a saved preference for one video)*:
     > `Use @pngtuber-video-studio to make a 16:9 YouTube explainer on quantum tunneling — turn captions ON for this video.`

*(Just wanted the skill? You're already set! Scroll down if you want to watch the demo and see how everything works under the hood.)*

---

## 🎥 Showcase Result

### ✈️ *"Why Are Airplane Windows Round?"*

https://github.com/user-attachments/assets/475ff9f9-58fc-469a-85e7-7394f098879c

| Highlight | What the Studio Generated End-to-End |
| :--- | :--- |
| **Visual World** | Warm archival parchment theme (`AVIATION ARCHIVE · ISSUE 1954`) with De Havilland Comet 1 callout |
| **Motion Graphics** | Animated water-tank pressure test with clamped counter (`407 → 2,189 → 3,060`) & progressive trim lines |
| **Character Framing** | Complete full-body Drive pose cropped waist-up with steady scene anchor |
| **Captions & Audio** | Unboxed kinetic captions with single orange hero accent, synced SFX, mastered to `-14 LUFS` |
| **Spec** | `43.8s` · `9:16` Vertical (`1080×1920`) · `24 FPS` |

---

## ✨ Why It Beats Generic AI Video Skills

| Problem in Typical AI Videos | How PNGTuber Video Studio Solves It |
| :--- | :--- |
| Frozen mouths or weird face glitches | **Universal syllable-rate lip-sync:** Every dialogue pose gets its own open/closed mouth frames driven by voiceover RMS peaks (4–6 Hz). |
| Character points at empty space | **Strict directional pointing:** Left points right/up-right. Right points left/up-left. Bottom points up. Top peeks point down. Never mirrors chest logos. |
| Tiny full-body character or awkward half-crop | **Full-body in Drive, waist-up in video:** Complete head-to-shoes assets live in Drive; videos scale them large and naturally edge-crop. |
| Repeating onboarding questions every chat | **Persistent memory:** Asks once (aspect ratio, captions, voice, music/SFX, visual theme) and saves it forever — never re-asks unless you ask to change it. |
| Broken Arabic / RTL or clunky boxes | **Multi-script & frosted-glass UI:** Built-in RTL shaping helper, aspect-aware safe zones (`9:16`, `16:9`, `1:1`, `4:5`), and Bento glassmorphism. |
| Missing scripts when sharing a Gemini link | **100% self-contained `SKILL.md`:** All core Python helpers are embedded directly inside `SKILL.md` — no extra files needed to install! |

---

## 🧠 How It Works (End-to-End Pipeline)

```mermaid
flowchart TD
    A["User runs @pngtuber-video-studio\nin Gemini Task Mode"] --> B{"Google Drive Connected?"}
    B -- No --> B1["Pause & ask user to connect Drive\n(explains 30+ GIF library)"]
    B -- Yes --> C{"Saved Preferences\nin Memory?"}
    C -- No --> C1["1-time onboarding questions:\nformat, captions, voice, music, theme"]
    C1 --> C2["Save to persistent memory\n(never re-ask on future chats)"]
    C -- Yes --> D["Phase 1: 30+ GIF Drive Marketplace"]
    C2 --> D
    D --> E["Reuse existing poses or generate\nmissing poses + verified mouth pairs"]
    E --> F["Phase 2: Syllable-Rate Lip-Sync\n+ Zero-Jitter Alpha Cleanup"]
    F --> G["Phase 3: Motion Graphics, Bento UI\n+ Pre-Render Assertions"]
    G --> H["Phase 4: Key-Frame Still Check\n+ Watch-and-Compare QA Loop"]
    H --> I["✅ Final MP4 + Updated Drive Library"]
```

---

## 🎭 The 30-GIF Full-Body Starter Marketplace

Every first-time user starts with **at least 30 verified full-body talking GIFs** stored in Google Drive (`Character Animation Library`). Whenever a future video needs a new gesture, emotion, or pointing angle, the studio creates it, QA-checks it, and adds it to your library forever.

<details>
<summary><strong>Click to expand all 30 starter poses</strong></summary>

| Category | Count | Starter Poses |
| :--- | :---: | :--- |
| **Core Talking & Presenting** | **7** | `talk_normal_standing`, `talk_explain_both_hands`, `talk_energetic_excited`, `talk_calm_serious`, `talk_wave_intro`, `talk_counting_fingers`, `idle_blink_only` |
| **Directional Pointing** | **6** | `point_right_talking`, `point_left_talking`, `point_up_talking`, `point_up_right_talking`, `point_up_left_talking`, `point_down_talking` |
| **Thinking & Analytical** | **6** | `think_chin_scratch_talking`, `think_deep_elbow_chest_talking`, `think_confused_talking`, `think_lightbulb_aha_talking`, `think_skeptical_talking`, `think_shrug_talking` |
| **Reactions & Emotions** | **7** | `react_amazed_talking`, `react_shocked_talking`, `react_solemn_sad_talking`, `react_laugh_happy_talking`, `react_victory_fists_talking`, `react_thumbs_up_talking`, `react_facepalm_talking` |
| **Edge-Peek & Dynamic** | **4** | `peek_left_edge_talk`, `peek_right_edge_talk`, `peek_top_upside_down_talk`, `action_clapping_talk` |

</details>

---

## 📦 Note on `SKILL.md` & `scripts/`

Gemini's shared skill link distributes a single **`SKILL.md`** file (without separate `scripts/` attachments). Because of that, **all essential Python helpers are embedded directly inside `SKILL.md`** so everyone gets the full studio experience from the one-click install link. *(The standalone `scripts/` files in this repo are kept only as optional developer references.)*

---

<div align="center">
  <sub>Built by <a href="https://github.com/CarlosPeterDev">@CarlosPeterDev</a> · Crafted for first-try-ready AI video creation in Gemini Task Mode</sub>
</div>
