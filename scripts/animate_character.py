#!/usr/bin/env python3
"""Assemble aligned transparent PNG poses into clean, jitter-free animated GIFs with syllable-rate audio lip-sync."""
import argparse
import math
import os
import wave
import struct
from collections import deque
from PIL import Image


def clean_alpha_islands(im):
    """Keep only the single largest connected component so no floating smudges or discs can survive."""
    w, h = im.size
    alpha = im.getchannel("A")
    px = alpha.load()

    visited = bytearray(w * h)
    largest_comp = []

    for y in range(h):
        for x in range(w):
            idx = y * w + x
            if visited[idx] or px[x, y] < 32:
                continue
            comp = []
            q = deque([(x, y)])
            visited[idx] = 1
            while q:
                cx, cy = q.popleft()
                comp.append((cx, cy))
                for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
                    if 0 <= nx < w and 0 <= ny < h:
                        nidx = ny * w + nx
                        if not visited[nidx] and px[nx, ny] >= 32:
                            visited[nidx] = 1
                            q.append((nx, ny))
            if len(comp) > len(largest_comp):
                largest_comp = comp

    cleaned = Image.new("L", (w, h), 0)
    cpx = cleaned.load()
    for cx, cy in largest_comp:
        cpx[cx, cy] = px[cx, cy]

    out = im.copy()
    out.putalpha(cleaned)
    return out


def load_and_align(paths, width=540, height=720):
    imgs = {}
    for k, p in paths.items():
        im = Image.open(p).convert("RGBA").resize((width, height), Image.Resampling.LANCZOS)
        im = clean_alpha_islands(im)
        imgs[k] = im

    idle_bb = imgs["idle"].getbbox()
    if not idle_bb:
        raise ValueError("Idle image is completely transparent after alpha cleanup.")
    base_bottom = idle_bb[3]
    lower_idle = imgs["idle"].crop((0, height // 2, width, height)).getbbox() or idle_bb
    base_cx = (lower_idle[0] + lower_idle[2]) // 2

    aligned = {}
    for k, im in imgs.items():
        bb = im.getbbox()
        if not bb:
            aligned[k] = im
            continue
        bottom = bb[3]
        lower_bb = im.crop((0, height // 2, width, height)).getbbox() or bb
        cx = (lower_bb[0] + lower_bb[2]) // 2
        dx = base_cx - cx
        dy = base_bottom - bottom
        canvas = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        canvas.paste(im, (dx, dy), im)
        aligned[k] = canvas

    return aligned, base_bottom


def rgba_to_gif_frame(im):
    alpha = im.getchannel("A")
    rgb = im.convert("RGB")
    p_im = rgb.quantize(colors=255, method=Image.Quantize.MEDIANCUT)
    mask = alpha.point(lambda a: 255 if a < 128 else 0)
    pal = p_im.getpalette()[: 255 * 3]
    pal += [0, 0, 0] * (256 - len(pal) // 3)
    p_im.putpalette(pal)
    p_im.paste(255, mask=mask)
    p_im.info["transparency"] = 255
    return p_im


def save_gif(out_dir, filename, frames_rgba, fps=24):
    dur_ms = int(round(1000 / fps))
    p_frames = [rgba_to_gif_frame(f) for f in frames_rgba]
    out_path = os.path.join(out_dir, filename)
    p_frames[0].save(
        out_path,
        save_all=True,
        append_images=p_frames[1:],
        duration=dur_ms,
        loop=0,
        disposal=2,
        transparency=255,
    )
    print(f"Saved {out_path} ({len(p_frames)} frames @ {fps} FPS)")
    return out_path


def compute_audio_rms_per_frame(wav_path, fps=24, silence_thresh=0.015):
    """Return list of booleans (mouth_open) per frame at natural syllable speed."""
    with wave.open(wav_path, "rb") as wf:
        sr = wf.getframerate()
        n_channels = wf.getnchannels()
        sampwidth = wf.getsampwidth()
        n_frames = wf.getnframes()
        raw = wf.readframes(n_frames)
    if sampwidth != 2:
        raise ValueError("Only 16-bit PCM WAV supported for lip-sync.")
    samples = struct.unpack(f"<{len(raw) // 2}h", raw)
    if n_channels > 1:
        samples = samples[::n_channels]

    step = max(1, int(round(sr / fps)))
    rms_vals = []
    for start in range(0, len(samples), step):
        chunk = samples[start : start + step]
        if not chunk:
            break
        rms = math.sqrt(sum((s / 32768.0) ** 2 for s in chunk) / len(chunk))
        rms_vals.append(rms)

    speaking = []
    for i, r in enumerate(rms_vals):
        if r < silence_thresh:
            speaking.append(False)
            continue
        win = rms_vals[max(0, i - 2) : min(len(rms_vals), i + 3)]
        local_avg = sum(win) / len(win)
        # Open on syllable peaks, close briefly on dips/consonant transitions (every ~4 frames max hold)
        is_peak = r >= local_avg * 0.90
        if is_peak and len(speaking) >= 3 and all(speaking[-3:]):
            speaking.append(False)
        else:
            speaking.append(is_peak)
    return speaking


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--idle", required=True, help="Closed-mouth pose PNG")
    parser.add_argument("--blink", required=False, default=None, help="Eyes-closed blink PNG")
    parser.add_argument("--wave", required=False, default=None, help="Waving greeting PNG")
    parser.add_argument("--explain", required=True, help="Open-mouth talking PNG")
    parser.add_argument("--point", required=False, default=None, help="Pointing/presenting PNG")
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--fps", type=int, default=24, help="Match target video FPS (default 24)")
    parser.add_argument("--audio", default=None, help="Optional 16-bit WAV path for syllable-rate audio lip-sync GIF")
    parser.add_argument("--out-name", default="02_talking_explaining.gif", help="Output GIF name when generating a single pose")
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    paths = {"idle": args.idle, "explain": args.explain}
    if args.blink:
        paths["blink"] = args.blink
    if args.wave:
        paths["wave"] = args.wave
    if args.point:
        paths["point"] = args.point

    aligned, _ = load_and_align(paths)

    if args.audio and os.path.exists(args.audio):
        speaking = compute_audio_rms_per_frame(args.audio, fps=args.fps)
        talk_frames = []
        for i, is_talk in enumerate(speaking):
            if "blink" in aligned and i % 72 in (50, 51, 52):
                talk_frames.append(aligned["blink"])
            else:
                talk_frames.append(aligned["explain"] if is_talk else aligned["idle"])
        save_gif(args.out_dir, args.out_name, talk_frames, args.fps)
        return

    # Standalone loop mode (fast natural syllable cadence: 3 frames open, 2 frames closed)
    talk_frames = []
    for i in range(48):
        if "blink" in aligned and (34 <= i <= 36):
            talk_frames.append(aligned["blink"])
        else:
            talk_frames.append(aligned["explain"] if (i % 5 < 3) else aligned["idle"])
    save_gif(args.out_dir, args.out_name, talk_frames, args.fps)

    if "blink" in aligned:
        idle_frames = [aligned["blink"] if (48 <= i <= 51) else aligned["idle"] for i in range(72)]
        save_gif(args.out_dir, "01_idle_breathing.gif", idle_frames, args.fps)
    if "wave" in aligned:
        wave_frames = [aligned["wave"] if (4 <= i <= 40) else aligned["idle"] for i in range(48)]
        save_gif(args.out_dir, "03_waving_greeting.gif", wave_frames, args.fps)
    if "point" in aligned:
        point_frames = [aligned["point"] if (3 <= i <= 42) else aligned["idle"] for i in range(48)]
        save_gif(args.out_dir, "04_pointing_presenting.gif", point_frames, args.fps)


if __name__ == "__main__":
    main()
