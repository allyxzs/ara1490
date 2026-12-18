import argparse
import json
import sys

from .core import analyze, chart_svg, deck, demo_terms, stats
from .server import serve

TITLES = {"en": "ARA 1490 — Astronomy Glossary (demo, 2026-12-18)",
          "pt": "ARA 1490 — Glossário de Astronomia (demo, 2026-12-18)",
          "es": "ARA 1490 — Glosario de Astronomía (demo, 2026-12-18)"}


def show(result, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for t in result["terms"]:
        entry = t[lang]
        print(f"- {entry['term']:<24} [{t['category']}] {entry['definition']}")
    s = result["stats"]
    cats = " · ".join(f"{k} {v}" for k, v in s["by_category"].items())
    print(f"{result['count']} shown · {s['count']} terms · {cats} · EN/PT/ES")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1490 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1490")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "glossary", "deck", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze({"lang": a.lang}), a.lang)
        return 0
    if a.cmd == "deck":
        cards = deck()
        print(TITLES.get(a.lang, TITLES["en"]))
        for i, t in enumerate(cards, 1):
            print(f"{i:>2}. {t[a.lang]['term']:<24} [{t['category']}]")
        print(f"{len(cards)} cards · deterministic deck (seed 1490)")
        return 0
    if a.cmd == "glossary":
        if not a.arg:
            print("usage: ara1490 glossary exemplo/busca.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            request = json.load(f)
        lang = request.get("lang", a.lang)
        show(analyze(request), lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_terms()))
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
