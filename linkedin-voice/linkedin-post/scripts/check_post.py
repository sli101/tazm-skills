#!/usr/bin/env python3
"""check_post.py - flags what makes a LinkedIn draft sound machine-written.

Usage:
  python check_post.py <draft.md|-> [--voice ~/.linkedin-voice/voice.md] [--kind post|reply]

Exit code 0 = no ❌ (warnings allowed), 1 = at least one ❌, 2 = bad input.
No dependencies beyond the Python 3.8+ standard library.
"""
import argparse
import os
import re
import sys

# Phrases that readers now recognise as "an AI wrote this". Lower-case match.
AI_PHRASES_EN = [
    "in today's fast-paced world", "in today's digital age", "in the ever-evolving",
    "ever-changing landscape", "navigate the landscape", "navigating the complexities",
    "i'm thrilled to announce", "i am thrilled to announce", "i'm excited to share",
    "i am excited to share", "i'm humbled", "game-changer", "game changer",
    "delve", "delving", "leverage", "unlock the power", "unleash", "elevate your",
    "tapestry", "testament to", "a journey of", "embark on", "in conclusion",
    "let's dive in", "dive into", "it's important to note", "it is important to note",
    "at the end of the day", "synergy", "cutting-edge", "seamless", "robust",
    "harness the power", "foster", "pivotal", "here's the thing", "here's why",
    "the result? ", "the best part?", "agree?", "thoughts?",
]
AI_PHRASES_AR = [
    "في عالم اليوم المتسارع", "في عالمنا المتسارع", "في ظل التطورات", "لا شك أن", "لا شك ان",
    "مما لا شك فيه", "رحلة ملهمة", "سعيد جدا أن أعلن", "سعيد جداً أن أعلن", "يسعدني أن أعلن",
    "يسعدني ان اعلن", "نقلة نوعية", "في الختام", "ختاماً", "ختاما", "بكل فخر واعتزاز",
    "لا يخفى على أحد", "من الجدير بالذكر", "تجدر الإشارة", "عالم متغير", "الغوص في",
]
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐✅❌]")
HASHTAG_RE = re.compile(r"(?<!\w)#[\w؀-ۿ]+")
SEE_MORE_CHARS = 210   # LinkedIn cuts the post around here (3 lines on mobile)


def read_text(path):
    if path == "-":
        return sys.stdin.read()
    with open(os.path.expanduser(path), encoding="utf-8") as f:
        return f.read()


def section(md, title):
    """Return the '- item' lines under '## title' in the voice file."""
    m = re.search(r"^##\s*" + re.escape(title) + r"\s*$(.*?)(?=^##\s|\Z)", md, re.M | re.S)
    if not m:
        return []
    body = re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S)
    items = [l.strip()[2:].strip().strip("«»\"'") for l in body.splitlines() if l.strip().startswith("- ")]
    return [i for i in items if i]


def setting(md, key, default=None):
    m = re.search(r"^-\s*" + re.escape(key) + r"\s*:\s*(.+)$", md, re.M | re.I)
    return m.group(1).strip() if m else default


def number_in(s, default):
    m = re.search(r"\d+", s or "")
    return int(m.group()) if m else default


def check(text, voice_md="", kind="post"):
    """Return (errors, warnings, stats)."""
    errors, warns = [], []
    body = re.sub(r"^---.*?---\s*", "", text, flags=re.S).strip()
    low = body.lower()

    for p in AI_PHRASES_EN + AI_PHRASES_AR:
        if p.lower() in low:
            errors.append(f"machine phrase: «{p.strip()}»")

    never = section(voice_md, "Never say") if voice_md else []
    for w in never:
        if w.lower() in low and not any(w.lower() == p.lower().strip() for p in AI_PHRASES_EN + AI_PHRASES_AR):
            errors.append(f"in your «Never say» list: «{w}»")

    dashes = body.count("—") + body.count("–")
    if dashes:
        errors.append(f"{dashes} long dash(es) (— or –): the #1 sign of AI text. Use a comma, a full stop or a new line.")

    words = re.findall(r"[\w؀-ۿ']+", body)
    n_words = len(words)
    emojis = len(EMOJI_RE.findall(body))
    tags = HASHTAG_RE.findall(body)

    max_emoji = number_in(setting(voice_md, "Emojis"), 2) if voice_md else 2
    max_tags = number_in(setting(voice_md, "Hashtags"), 3) if voice_md else 3
    if (setting(voice_md, "Emojis") or "").lower().startswith("none"):
        max_emoji = 0
    if (setting(voice_md, "Hashtags") or "").lower().startswith("none"):
        max_tags = 0
    if emojis > max_emoji:
        errors.append(f"{emojis} emojis, your voice file allows {max_emoji}")
    if len(tags) > max_tags:
        errors.append(f"{len(tags)} hashtags, your voice file allows {max_tags}")

    excl = body.count("!")
    if excl > 2:
        warns.append(f"{excl} exclamation marks: sounds like an ad, keep 0-2")

    paras = [p for p in re.split(r"\n\s*\n", body) if p.strip()]
    long_paras = [p for p in paras if len(p.splitlines()) > 4 or len(p) > 400]
    if long_paras:
        warns.append(f"{len(long_paras)} paragraph(s) longer than 4 lines: LinkedIn readers skim, split them")

    if kind == "post":
        first = body.split("\n\n")[0]
        if len(first) > SEE_MORE_CHARS:
            errors.append(f"opening is {len(first)} characters: it gets cut by «see more» (~{SEE_MORE_CHARS}). Shorten the first lines.")
        length = (setting(voice_md, "Length", "medium") or "medium").lower() if voice_md else "medium"
        limits = {"short": (20, 120), "medium": (60, 250), "long": (120, 600)}
        lo, hi = next((v for k, v in limits.items() if k in length), (60, 250))
        if n_words > hi:
            errors.append(f"{n_words} words, your voice file says {length} (≤{hi})")
        elif n_words < lo:
            warns.append(f"{n_words} words, short for {length} (≥{lo})")
    else:
        if n_words > 90:
            errors.append(f"{n_words} words: a reply or DM should stay under ~80")
        if re.search(r"^(great|amazing|awesome|nice) post", low):
            errors.append("starts with empty praise («Great post»): add something specific instead")

    sentences = [s for s in re.split(r"[.!?؟\n]+", body) if len(s.split()) >= 3]
    if len(sentences) >= 5:
        lens = [len(s.split()) for s in sentences]
        avg = sum(lens) / len(lens)
        spread = max(lens) - min(lens)
        if spread < 5:
            warns.append(f"every sentence is about {avg:.0f} words long: real people mix short and long")

    triads = re.findall(r"\b\w+, \w+,? and \w+\b", body)
    if len(triads) >= 2:
        warns.append(f"{len(triads)} lists of three («X, Y and Z»): a common AI rhythm")

    used = section(voice_md, "Words I use") if voice_md else []
    hits = [w for w in used if w.lower() in low]
    if used and not hits:
        warns.append("none of your «Words I use» appear: does it still sound like you?")

    stats = {"words": n_words, "emojis": emojis, "hashtags": len(tags), "your_words_used": hits}
    return errors, warns, stats


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("draft")
    ap.add_argument("--voice", default="~/.linkedin-voice/voice.md")
    ap.add_argument("--kind", choices=["post", "reply"], default="post")
    a = ap.parse_args()
    try:
        text = read_text(a.draft)
    except OSError as e:
        print(f"cannot read draft: {e}")
        return 2
    voice_md = ""
    vp = os.path.expanduser(a.voice)
    if os.path.exists(vp):
        with open(vp, encoding="utf-8") as f:
            voice_md = f.read()
    else:
        print(f"⚠ no voice file at {vp}: run linkedin-voice-setup first. Checking with defaults.")
    errors, warns, stats = check(text, voice_md, a.kind)
    for e in errors:
        print("❌", e)
    for w in warns:
        print("⚠", w)
    print(f"words {stats['words']} · emojis {stats['emojis']} · hashtags {stats['hashtags']} · your words used: {', '.join(stats['your_words_used']) or '-'}")
    print("✅ sounds like a person" if not errors else f"❌ {len(errors)} thing(s) to fix")
    return 1 if errors else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
