import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from astronomy_glossary.core import (LANGS, analyze, chart_svg, deck,
                                     demo_terms, search_terms, stats,
                                     validate_terms)
from astronomy_glossary.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestGlossary(unittest.TestCase):
    def test_demo_terms_trilingual(self):
        terms = demo_terms()
        self.assertEqual(len(terms), 25)
        for t in terms:
            for lang in LANGS:
                self.assertTrue(t[lang]["term"], (t["id"], lang))
                self.assertTrue(t[lang]["definition"], (t["id"], lang))
        s = stats()
        self.assertEqual(s["count"], 25)
        self.assertEqual(sum(s["by_category"].values()), 25)
        self.assertEqual(s["languages"], ["en", "pt", "es"])

    def test_search_across_languages_and_accents(self):
        self.assertTrue(any(t["id"] == "star" for t in search_terms("estrela", "pt")))
        self.assertTrue(any(t["id"] == "galaxy" for t in search_terms("galaxia", "es")))
        self.assertTrue(any(t["id"] == "orbit" for t in search_terms("orbita", "en")))
        self.assertEqual(search_terms("zzzz-nothing"), [])

    def test_category_filter_and_sorting(self):
        stars = search_terms("", "en", "stars")
        self.assertEqual(len(stars), 6)
        self.assertTrue(all(t["category"] == "stars" for t in stars))
        names = [t["en"]["term"] for t in stars]
        self.assertEqual(names, sorted(names, key=str.lower))

    def test_deck_deterministic(self):
        a = [t["id"] for t in deck()]
        b = [t["id"] for t in deck()]
        self.assertEqual(a, b)
        self.assertEqual(len(set(a)), 25)
        self.assertNotEqual(a, sorted(a))

    def test_analyze(self):
        r = analyze({"query": "estrela", "lang": "pt", "category": "stars"})
        self.assertEqual(r["agent"], "ara1490")
        self.assertGreaterEqual(r["count"], 1)
        self.assertEqual(r["stats"]["count"], 25)

    def test_errors(self):
        with self.assertRaises(ValueError):
            validate_terms([])
        bad = [dict(demo_terms()[0], category="cooking")]
        with self.assertRaises(ValueError):
            validate_terms(bad)
        missing = [dict(demo_terms()[0], es={"term": "", "definition": ""})]
        with self.assertRaises(ValueError):
            validate_terms(missing)
        with self.assertRaises(ValueError):
            search_terms("", "fr")
        with self.assertRaises(ValueError):
            search_terms("", "en", "cooking")

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("Terms by category", chart_svg())
        self.assertIn("25 terms", chart_svg())

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1490-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        for key in ["title", "subtitle", "deck", "indicators", "allCards",
                    "searchBtn", "limits", "stars", "galaxies"]:
            self.assertEqual(len(re.findall(r'(?<![A-Za-z])' + key + r':"', PAGE)), 3, key)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif",
                         "assets/print.png", "assets/grafico.svg"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/busca.json"), encoding="utf-8") as fh:
            r = analyze(json.load(fh))
        self.assertGreaterEqual(r["count"], 1)


if __name__ == "__main__":
    unittest.main()
