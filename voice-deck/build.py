"""يبني عرض الصوت واليد: deck.json + template.html ← ملف HTML واحد، ويفحصه.

    python build.py deck.json            ← يطلّع deck.html جنب deck.json
    python build.py deck.json --check    ← يفحص بس (بدون كتابة)

الفحص (لازم يطلع ✅ قبل ما تعطيه لصاحبه):
  - كل شريحة لها نوع معروف وعنوان، والبطاقات لها اسم، والسؤال له خيارين أو أكثر.
  - الألوان hex، والنص مقروء على الخلفية وعلى البطاقة وعلى لون التمييز (تباين ≥ 4.5).
  - الخط من Google Fonts (اسم بس، بدون رابط ملف خط مدفوع).
  - ما فيه شريحتين بنفس العنوان (أمر «اعرض …» يحتار).
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
TYPES = {"title", "bullets", "cards", "question"}


def lum(hex_: str) -> float:
    h = hex_.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a: str, b: str) -> float:
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def check(deck: dict) -> list[str]:
    errs = []
    th = deck.get("theme", {})
    for k in ("bg", "ink", "accent", "card"):
        v = th.get(k, "")
        if not re.fullmatch(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})", v or ""):
            errs.append(f"theme.{k} لازم لون hex (مثل #1a1a2e)، الموجود: {v!r}")
    if not errs:
        for k in ("bg", "card", "accent"):
            c = contrast(th["ink"], th[k])
            if c < 4.5:
                errs.append(f"النص ({th['ink']}) على {k} ({th[k]}) تباينه {c:.1f} — أقل من 4.5، ما ينقرا من بعيد")
    font = th.get("font", "")
    if not font or "/" in font or "." in font:
        errs.append("theme.font لازم اسم خط من Google Fonts بس (مثل Tajawal أو Cairo)")
    if not deck.get("lang"):
        errs.append("lang ناقص (ar-KW للعربي، en-US للإنجليزي)")
    slides = deck.get("slides") or []
    if len(slides) < 2:
        errs.append("العرض يحتاج شريحتين على الأقل")
    seen = set()
    for i, s in enumerate(slides, 1):
        t = s.get("type")
        if t not in TYPES:
            errs.append(f"شريحة {i}: النوع {t!r} مو معروف ({', '.join(sorted(TYPES))})")
        if not s.get("title"):
            errs.append(f"شريحة {i}: بدون عنوان")
        elif s["title"] in seen:
            errs.append(f"شريحة {i}: العنوان «{s['title']}» مكرر")
        seen.add(s.get("title"))
        if t == "cards":
            items = s.get("items") or []
            if not items:
                errs.append(f"شريحة {i}: بطاقات بدون عناصر")
            for k, it in enumerate(items, 1):
                if not it.get("name"):
                    errs.append(f"شريحة {i} بطاقة {k}: بدون اسم")
                if "value" in it and not isinstance(it["value"], (int, float)):
                    errs.append(f"شريحة {i} بطاقة {k}: value لازم رقم (للترتيب)")
        if t == "bullets" and not s.get("items"):
            errs.append(f"شريحة {i}: نقاط بدون عناصر")
        if t == "question" and len(s.get("options") or []) < 2:
            errs.append(f"شريحة {i}: السؤال يحتاج خيارين أو أكثر")
    return errs


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    src = pathlib.Path(sys.argv[1]).resolve()
    deck = json.loads(src.read_text(encoding="utf-8"))
    errs = check(deck)
    if errs:
        print("❌ العرض فيه مشاكل:")
        for e in errs:
            print("  -", e)
        return 1
    print(f"✅ الفحص: {len(deck['slides'])} شرائح، الخط {deck['theme']['font']}، اللغة {deck['lang']}")
    if "--check" in sys.argv:
        return 0
    tpl = (HERE / "template.html").read_text(encoding="utf-8")
    body = json.dumps(deck, ensure_ascii=False, indent=1).replace("</", "<\\/")
    title = deck.get("title", "عرض")
    html = tpl.replace("__DECK_JSON__", body).replace("__TITLE__", title.replace("<", ""))
    out = src.with_suffix(".html")
    out.write_text(html, encoding="utf-8")
    print(f"✅ انكتب: {out}")
    print("شغّله: python -m http.server 8000  (بنفس المجلد) ثم افتح بكروم http://localhost:8000/" + out.name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
