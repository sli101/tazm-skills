#!/usr/bin/env python3
"""reel-check: measure the first seconds of a vertical video before posting.

Usage:
    python check.py my_reel.mp4 [--out reel_check_out]

Outputs (in --out):
    frames/f_0.00.jpg ...   frames at 0, 0.25, 0.5 ... 3.0 s, then 1 per second
    sheet_first3.jpg        contact sheet of the first 3 seconds (numbered)
    sheet_all.jpg           one frame per second for the whole reel
    measures.json           numbers Claude uses to judge (see SKILL.md)
    measures.md             the same numbers, readable

Needs: ffmpeg + ffprobe on PATH (or `pip install imageio-ffmpeg`), and Pillow.
Nothing is uploaded anywhere: everything runs on your machine.
"""
import argparse, json, os, re, shutil, subprocess, sys

def find_ffmpeg():
    ff = shutil.which("ffmpeg")
    fp = shutil.which("ffprobe")
    if ff:
        return ff, fp
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe(), None
    except ImportError:
        sys.exit("ffmpeg not found. Install it, or run: pip install imageio-ffmpeg")

FF, FP = find_ffmpeg()

def run(args):
    return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")

def probe(path):
    """duration, width, height, fps, has_audio — via ffprobe or ffmpeg -i."""
    info = {"duration": None, "width": None, "height": None, "fps": None, "has_audio": False}
    err = run([FF, "-hide_banner", "-i", path]).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    if m:
        info["duration"] = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
    m = re.search(r"Video:.*?(\d{2,5})x(\d{2,5})", err)
    if m:
        info["width"], info["height"] = int(m[1]), int(m[2])
    m = re.search(r"([\d.]+) fps", err)
    if m:
        info["fps"] = float(m[1])
    info["has_audio"] = "Audio:" in err
    return info

def grab(path, t, out):
    run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", path,
         "-frames:v", "1", "-vf", "scale=360:-2", "-q:v", "3", out])
    return os.path.exists(out)

def sheet(paths, labels, out, cols):
    from PIL import Image, ImageDraw
    ims = [Image.open(p).convert("RGB") for p in paths]
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * w, rows * (h + 28)), (20, 20, 20))
    d = ImageDraw.Draw(S)
    for i, (im, lab) in enumerate(zip(ims, labels)):
        x, y = (i % cols) * w, (i // cols) * (h + 28)
        S.paste(im.resize((w, h)), (x, y + 28))
        d.text((x + 8, y + 6), lab, fill=(255, 255, 255))
    S.save(out, quality=85)

def motion_per_second(path, dur):
    """Mean absolute frame difference per second (0-255 scale). Low = image almost still."""
    n = int(min(dur, 90))
    res = run([FF, "-hide_banner", "-loglevel", "info", "-t", str(n), "-i", path,
               "-vf", "fps=10,scale=160:-2,format=gray,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG",
               "-f", "null", "-"]).stderr
    vals = [float(v) for v in re.findall(r"lavfi\.signalstats\.YAVG=([\d.]+)", res)]
    vals = [0.0] + vals  # value i = change between frame i-1 and frame i (frame 0 has none)
    per = []
    for s in range(n):
        chunk = vals[s * 10:(s + 1) * 10]
        per.append(round(sum(chunk) / len(chunk), 2) if chunk else 0.0)
    return per

def scene_cuts(path, dur):
    res = run([FF, "-hide_banner", "-i", path, "-vf", "select='gt(scene,0.3)',showinfo",
               "-f", "null", "-"]).stderr
    return [round(float(t), 2) for t in re.findall(r"pts_time:([\d.]+)", res)]

def audio_measures(path):
    out = {"first_sound_sec": None, "silences": [], "mean_db": None}
    res = run([FF, "-hide_banner", "-i", path, "-af", "silencedetect=n=-40dB:d=0.3", "-f", "null", "-"]).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", res)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", res)]
    pairs = list(zip(starts, ends + [None] * (len(starts) - len(ends))))
    out["silences"] = [{"from": round(a, 2), "to": round(b, 2) if b else None} for a, b in pairs]
    if pairs and pairs[0][0] <= 0.05 and pairs[0][1]:
        out["first_sound_sec"] = round(pairs[0][1], 2)
    else:
        out["first_sound_sec"] = 0.0
    vol = run([FF, "-hide_banner", "-i", path, "-af", "volumedetect", "-f", "null", "-"]).stderr
    m = re.search(r"mean_volume: (-?[\d.]+) dB", vol)
    if m:
        out["mean_db"] = float(m[1])
    return out

def black_start(path):
    res = run([FF, "-hide_banner", "-t", "1", "-i", path, "-vf", "blackdetect=d=0.1:pix_th=0.10",
               "-f", "null", "-"]).stderr
    m = re.search(r"black_start:([\d.]+) black_end:([\d.]+)", res)
    return (float(m[1]), float(m[2])) if m else None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out", default="reel_check_out")
    a = ap.parse_args()
    if not os.path.exists(a.video):
        sys.exit(f"file not found: {a.video}")
    os.makedirs(os.path.join(a.out, "frames"), exist_ok=True)
    info = probe(a.video)
    dur = info["duration"] or 0
    if dur <= 0:
        sys.exit("could not read the video duration")

    # first 3 seconds, every 0.25s
    first = [round(i * 0.25, 2) for i in range(13) if i * 0.25 < dur]
    fpaths = []
    for t in first:
        p = os.path.join(a.out, "frames", f"f_{t:05.2f}.jpg")
        if grab(a.video, t, p):
            fpaths.append(p)
    sheet(fpaths, [f"{os.path.basename(p)[2:-4]}s" for p in fpaths], os.path.join(a.out, "sheet_first3.jpg"), cols=5)

    # whole reel, 1 per second
    all_t = [float(s) for s in range(int(dur) + 1) if s < dur]
    apaths = []
    for t in all_t:
        p = os.path.join(a.out, "frames", f"s_{int(t):03d}.jpg")
        if grab(a.video, t, p):
            apaths.append(p)
    sheet(apaths, [f"{int(t)}s" for t in all_t[:len(apaths)]], os.path.join(a.out, "sheet_all.jpg"), cols=6)

    motion = motion_per_second(a.video, dur)
    cuts = scene_cuts(a.video, dur)
    aud = audio_measures(a.video) if info["has_audio"] else {"first_sound_sec": None, "silences": [], "mean_db": None}
    blk = black_start(a.video)
    still_secs = [i for i, v in enumerate(motion) if v < 1.0]
    vertical = bool(info["width"] and info["height"] and info["height"] > info["width"])

    m = {
        "file": os.path.basename(a.video), "duration_sec": round(dur, 2),
        "size": f'{info["width"]}x{info["height"]}', "vertical_9x16": vertical,
        "has_audio": info["has_audio"], "first_sound_sec": aud["first_sound_sec"],
        "black_at_start": blk, "motion_per_second": motion,
        "still_seconds": still_secs,
        "still_share_pct": round(100 * len(still_secs) / max(1, len(motion)), 1),
        "cuts_sec": cuts, "cuts_in_first3": len([c for c in cuts if c <= 3]),
        "silences_over_0.6s": [s for s in aud["silences"] if s["to"] and s["to"] - s["from"] > 0.6 and s["from"] > 0.05 and s["to"] < dur - 0.15],
        "mean_volume_db": aud["mean_db"],
        "files": {"first3": "sheet_first3.jpg", "all": "sheet_all.jpg", "frames": "frames/"},
    }
    with open(os.path.join(a.out, "measures.json"), "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=1)

    flags = []
    if blk and blk[0] < 0.05: flags.append("⚠ black frame at the start")
    if m["first_sound_sec"] is not None and m["first_sound_sec"] > 0.3: flags.append(f"⚠ first sound only at {m['first_sound_sec']}s")
    if not info["has_audio"]: flags.append("⚠ no audio track")
    if motion and motion[0] < 1.0: flags.append("⚠ second 0 is almost still (nothing moves at the start)")
    if m["still_share_pct"] > 15: flags.append(f"⚠ {m['still_share_pct']}% of seconds are almost still")
    if m["silences_over_0.6s"]: flags.append(f"⚠ {len(m['silences_over_0.6s'])} silence(s) longer than 0.6s mid-reel")
    if not vertical: flags.append("⚠ not vertical (9:16)")
    if dur > 90: flags.append("⚠ longer than 90s")
    md = [f"# reel-check — {m['file']}", "",
          f"- duration: {m['duration_sec']}s · size {m['size']} · vertical: {vertical}",
          f"- first sound: {m['first_sound_sec']}s · mean volume: {m['mean_volume_db']} dB",
          f"- cuts in first 3s: {m['cuts_in_first3']} · all cuts: {cuts[:20]}",
          f"- motion per second (0 = still, >3 = lively): {motion}",
          f"- almost-still seconds: {still_secs} ({m['still_share_pct']}%)",
          f"- long silences: {m['silences_over_0.6s']}", "",
          "## flags", *(flags or ["none"]), "",
          "Next: open sheet_first3.jpg and sheet_all.jpg and judge with checklist.md."]
    with open(os.path.join(a.out, "measures.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print("\n".join(md))

if __name__ == "__main__":
    main()
