#!/usr/bin/env python3
"""Reusable Python motion-graphics & synthesized SFX toolkit for PNGTuber Video Studio.

Provides aspect-aware safe zones, RTL/Arabic text shaping helpers, clamped easing/spring
math, parallax push-in, Vox-style highlighter sweeps, progressive annotations,
frosted-glass Bento UI helpers, film grain/vignette overlays, and deterministic
16-bit WAV SFX synthesis with zero external downloads.
"""
import math
import os
import random
import struct
import wave
from PIL import Image, ImageDraw, ImageFilter


def clamp(val, lo=0.0, hi=1.0):
    return max(lo, min(hi, val))


def clamp_lerp(a, b, t):
    """Clamped linear interpolation so counters/bars never overshoot their target."""
    t = clamp(t, 0.0, 1.0)
    return a + (b - a) * t


def ease_out_cubic(t):
    t = clamp(t, 0.0, 1.0)
    return 1.0 - (1.0 - t) ** 3


def ease_in_out_cubic(t):
    t = clamp(t, 0.0, 1.0)
    return 4 * t * t * t if t < 0.5 else 1 - ((-2 * t + 2) ** 3) / 2


def spring_settle(t, damping=6.0, freq=12.0):
    """Damped spring curve (0 -> ~1.0 with subtle natural overshoot and settle)."""
    t = clamp(t, 0.0, 1.0)
    if t == 0.0:
        return 0.0
    if t == 1.0:
        return 1.0
    val = 1.0 - math.exp(-damping * t) * math.cos(freq * t)
    return clamp(val, 0.0, 1.15)


def get_safe_zone(width, height):
    """Return safe bounding box (x1, y1, x2, y2) and min font sizes for 9:16, 16:9, 1:1, or 4:5."""
    ratio = width / float(max(1, height))
    if ratio < 0.7:
        # 9:16 vertical (Shorts / Reels / TikTok)
        top = int(round(height * (200 / 1920)))
        bottom = int(round(height * (300 / 1920)))
        side = int(round(width * 0.05))
        return {
            "box": (side, top, width - side, height - bottom),
            "headline_min_px": max(32, int(round(width * 56 / 1080))),
            "caption_min_px": max(28, int(round(width * 56 / 1080))),
            "aspect": "9:16",
        }
    if ratio > 1.4:
        # 16:9 landscape (YouTube)
        side = int(round(width * 0.05))
        top = int(round(height * 0.06))
        bottom = int(round(height * 0.11))
        return {
            "box": (side, top, width - side, height - bottom),
            "headline_min_px": max(28, int(round(height * 48 / 1080))),
            "caption_min_px": max(24, int(round(height * 42 / 1080))),
            "aspect": "16:9",
        }
    # 1:1 square or 4:5 portrait feed
    side = int(round(width * 0.065))
    top = int(round(height * 0.07))
    bottom = int(round(height * 0.095))
    return {
        "box": (side, top, width - side, height - bottom),
        "headline_min_px": max(28, int(round(width * 48 / 1080))),
        "caption_min_px": max(24, int(round(width * 44 / 1080))),
        "aspect": "4:5" if ratio < 0.92 else "1:1",
    }


def _contains_rtl(text):
    for ch in text:
        code = ord(ch)
        if 0x0590 <= code <= 0x08FF or 0xFB1D <= code <= 0xFEFC:
            return True
    return False


def shape_text_for_render(text):
    """Safely reshape Arabic/Hebrew RTL text when arabic_reshaper and python-bidi are installed."""
    if not text or not _contains_rtl(text):
        return text
    try:
        import arabic_reshaper
        from bidi.algorithm import get_display

        return get_display(arabic_reshaper.reshape(text))
    except ImportError:
        return text


def ken_burns_crop(img, t, zoom_start=1.0, zoom_end=1.08, pan_x=0.0, pan_y=0.0):
    """Smooth slow zoom + pan on a still image so no background ever feels frozen."""
    w, h = img.size
    z = clamp_lerp(zoom_start, zoom_end, ease_in_out_cubic(t))
    cw = max(1, int(round(w / z)))
    ch = max(1, int(round(h / z)))
    cx = w / 2.0 + pan_x * (w - cw) * 0.5 * clamp_lerp(-1.0, 1.0, t)
    cy = h / 2.0 + pan_y * (h - ch) * 0.5 * clamp_lerp(-1.0, 1.0, t)
    left = int(clamp(cx - cw / 2.0, 0, w - cw))
    top = int(clamp(cy - ch / 2.0, 0, h - ch))
    return img.crop((left, top, left + cw, top + ch)).resize((w, h), Image.Resampling.BILINEAR)


def draw_glass_card(base_rgba, box, radius=24, blur_radius=14, tint=(20, 26, 40, 165), border=(255, 255, 255, 65), border_width=2):
    """Draw a sleek frosted-glass Bento UI card over the background at box=(x1, y1, x2, y2)."""
    x1, y1, x2, y2 = [int(v) for v in box]
    out = base_rgba.copy()
    region = out.crop((x1, y1, x2, y2)).filter(ImageFilter.GaussianBlur(radius=blur_radius))
    mask = Image.new("L", (x2 - x1, y2 - y1), 0)
    mdraw = ImageDraw.Draw(mask)
    mdraw.rounded_rectangle([0, 0, x2 - x1 - 1, y2 - y1 - 1], radius=radius, fill=255)
    out.paste(region, (x1, y1), mask)

    overlay = Image.new("RGBA", out.size, (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    odraw.rounded_rectangle([x1, y1, x2, y2], radius=radius, fill=tint, outline=border, width=border_width)
    return Image.alpha_composite(out, overlay)


def draw_highlighter_sweep(base_rgba, box, t, color=(255, 224, 60, 150), radius=8):
    """Draw a progressive Vox-style highlighter stroke sweeping left-to-right across box=(x1,y1,x2,y2)."""
    p = ease_out_cubic(t)
    if p <= 0.0:
        return base_rgba
    x1, y1, x2, y2 = box
    cur_x2 = int(round(x1 + (x2 - x1) * p))
    if cur_x2 <= x1:
        return base_rgba
    overlay = Image.new("RGBA", base_rgba.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    draw.rounded_rectangle([x1, y1, cur_x2, y2], radius=radius, fill=color)
    return Image.alpha_composite(base_rgba, overlay)


def draw_progress_line(base_rgba, p1, p2, t, color=(0, 210, 255, 255), width=6):
    """Progressive line/underline annotation ('Trim Paths' style) from p1 to p2."""
    p = ease_out_cubic(t)
    if p <= 0.0:
        return base_rgba
    x1, y1 = p1
    x2, y2 = p2
    cx = x1 + (x2 - x1) * p
    cy = y1 + (y2 - y1) * p
    overlay = Image.new("RGBA", base_rgba.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    draw.line([(x1, y1), (cx, cy)], fill=color, width=width)
    return Image.alpha_composite(base_rgba, overlay)


def make_vignette_mask(size, strength=0.35):
    """Create a soft radial vignette overlay (RGBA) to give scenes cinematic depth."""
    w, h = size
    mask = Image.new("L", (w, h), 0)
    draw = ImageDraw.Draw(mask)
    steps = 24
    for i in range(steps):
        frac = i / float(steps - 1)
        pad_x = int(w * 0.45 * frac)
        pad_y = int(h * 0.45 * frac)
        alpha = int(255 * strength * (1.0 - frac) ** 1.6)
        draw.ellipse([pad_x, pad_y, w - pad_x, h - pad_y], outline=alpha, width=max(1, int(max(w, h) / 20)))
    mask = mask.filter(ImageFilter.GaussianBlur(radius=max(8, min(w, h) // 18)))
    vig = Image.new("RGBA", (w, h), (0, 0, 0, 255))
    vig.putalpha(mask)
    return vig


def make_grain_tile(size=(256, 256), intensity=14, seed=42):
    """Create a subtle monochrome grain overlay tile (RGBA) to remove sterile flat vector look."""
    rng = random.Random(seed)
    w, h = size
    g = Image.new("RGBA", (w, h), (128, 128, 128, 0))
    px = g.load()
    for y in range(h):
        for x in range(w):
            v = rng.randint(0, 255)
            px[x, y] = (v, v, v, intensity)
    return g


def _write_wav(path, samples, sr=44100):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        frames = bytearray()
        for s in samples:
            v = int(max(-1.0, min(1.0, s)) * 32767)
            frames.extend(struct.pack("<h", v))
        wf.writeframes(bytes(frames))


def synthesize_sfx_kit(out_dir, sr=44100):
    """Synthesize a zero-download deterministic 16-bit WAV SFX kit for video edits."""
    rng = random.Random(1337)
    paths = {}

    # 1. Soft UI Pop
    n = int(sr * 0.12)
    pop = []
    phase = 0.0
    for i in range(n):
        t = i / n
        freq = 520.0 * math.exp(-t * 4.5) + 90.0
        env = math.sin(math.pi * t) ** 0.7 * math.exp(-t * 3.0)
        phase += 2.0 * math.pi * freq / sr
        pop.append(0.45 * env * math.sin(phase))
    p = os.path.join(out_dir, "sfx_pop.wav")
    _write_wav(p, pop, sr)
    paths["pop"] = p

    # 2. Transition Whoosh
    n = int(sr * 0.35)
    whoosh = []
    lp = 0.0
    for i in range(n):
        t = i / n
        env = math.sin(math.pi * t) ** 1.4
        alpha = 0.04 + 0.25 * math.sin(math.pi * t)
        noise = rng.uniform(-1.0, 1.0)
        lp = lp + alpha * (noise - lp)
        whoosh.append(0.55 * env * lp)
    p = os.path.join(out_dir, "sfx_whoosh.wav")
    _write_wav(p, whoosh, sr)
    paths["whoosh"] = p

    # 3. Impact Thump
    n = int(sr * 0.28)
    thump = []
    phase = 0.0
    for i in range(n):
        t = i / n
        freq = 120.0 * math.exp(-t * 6.0) + 38.0
        env = math.exp(-t * 7.5)
        phase += 2.0 * math.pi * freq / sr
        thump.append(0.65 * env * math.sin(phase))
    p = os.path.join(out_dir, "sfx_thump.wav")
    _write_wav(p, thump, sr)
    paths["thump"] = p

    # 4. Marker Swipe
    n = int(sr * 0.22)
    swipe = []
    lp = 0.0
    for i in range(n):
        t = i / n
        env = math.sin(math.pi * t) ** 0.8
        noise = rng.uniform(-1.0, 1.0)
        lp = lp + 0.35 * (noise - lp)
        swipe.append(0.22 * env * (noise - lp))
    p = os.path.join(out_dir, "sfx_marker.wav")
    _write_wav(p, swipe, sr)
    paths["marker"] = p

    return paths


def ffmpeg_loudnorm_filter(target_i=-14.0, target_tp=-1.0, target_lra=11.0):
    """Return FFmpeg delivery loudness filter string for YouTube/Shorts (-14 LUFS / -1 dBTP)."""
    return f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}"
