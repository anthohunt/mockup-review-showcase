"""Consistency checks for the showcase repository (README, images, diagrams).

Run with: python -m unittest discover -s tests -v
Set CHECK_EXTERNAL_LINKS=1 to also request every external link.
"""
import os
import re
import unittest
import urllib.request
import xml.dom.minidom
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READMES = {"en": ROOT / "README.md", "fr": ROOT / "README.fr.md"}
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
MAX_GIF_BYTES = 2_000_000

# Patterns that must never appear in published text files.
FORBIDDEN = {
    "email address": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "IPv4 address": re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b"),
    "local path": re.compile(r"(?:/home/\w|/Users/\w|[A-Za-z]:\\\\)"),
    "Google Drive link": re.compile(r"drive\.google\.com"),
    "API key": re.compile(r"(?:sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})"),
    "employer name": re.compile(r"\bdell\b", re.IGNORECASE),
}


def read(path):
    return path.read_text(encoding="utf-8")


def links(path):
    return LINK_RE.findall(read(path))


def published_text_files():
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or "tests" in path.parts or ".claude" in path.parts:
            continue
        if path.name.startswith(("audit-", "revue-")):
            continue
        if path.is_file() and path.suffix in {".md", ".svg", ".yml", ""}:
            yield path


class LocalLinks(unittest.TestCase):
    def test_every_local_link_and_image_exists(self):
        for lang, readme in READMES.items():
            for target in links(readme):
                if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                    continue
                with self.subTest(readme=readme.name, target=target):
                    self.assertTrue((ROOT / target).is_file(), f"missing file {target}")

    def test_every_image_has_alt_text(self):
        for readme in READMES.values():
            for alt, target in IMAGE_RE.findall(read(readme)):
                with self.subTest(readme=readme.name, target=target):
                    self.assertGreaterEqual(len(alt.split()), 3)

    def test_external_links_use_https(self):
        for readme in READMES.values():
            for target in links(readme):
                if target.startswith("http"):
                    with self.subTest(target=target):
                        self.assertTrue(target.startswith("https://"))


class Translations(unittest.TestCase):
    def test_same_number_of_sections_and_bullets(self):
        en, fr = read(READMES["en"]), read(READMES["fr"])
        for pattern in (r"^## ", r"^- "):
            with self.subTest(pattern=pattern):
                self.assertEqual(
                    len(re.findall(pattern, en, re.M)), len(re.findall(pattern, fr, re.M))
                )

    def test_same_figures_in_both_languages(self):
        figures = lambda text: sorted(re.findall(r"\b\d+\b", text))
        self.assertEqual(figures(read(READMES["en"])), figures(read(READMES["fr"])))

    def test_language_switch_points_to_the_other_file(self):
        self.assertIn("(README.fr.md)", read(READMES["en"]).splitlines()[0])
        self.assertIn("(README.md)", read(READMES["fr"]).splitlines()[0])


class Assets(unittest.TestCase):
    def test_svg_diagrams_are_well_formed_and_titled(self):
        for svg in (ROOT / "docs").glob("*.svg"):
            with self.subTest(svg=svg.name):
                doc = xml.dom.minidom.parse(str(svg))
                self.assertTrue(doc.getElementsByTagName("title"))

    def test_gifs_are_valid_and_reasonably_small(self):
        for gif in (ROOT / "docs").glob("*.gif"):
            with self.subTest(gif=gif.name):
                self.assertIn(gif.read_bytes()[:6], (b"GIF87a", b"GIF89a"))
                self.assertLess(gif.stat().st_size, MAX_GIF_BYTES)


class PrivateData(unittest.TestCase):
    def test_no_private_data_in_published_files(self):
        for path in published_text_files():
            text = read(path)
            for label, pattern in FORBIDDEN.items():
                with self.subTest(file=str(path.relative_to(ROOT)), check=label):
                    self.assertIsNone(pattern.search(text), f"{label} found")


@unittest.skipUnless(os.environ.get("CHECK_EXTERNAL_LINKS"), "set CHECK_EXTERNAL_LINKS=1")
class ExternalLinks(unittest.TestCase):
    # LinkedIn refuses automated requests, so it cannot be checked this way.
    SKIP = ("linkedin.com",)

    def test_external_links_answer(self):
        targets = {t for r in READMES.values() for t in links(r) if t.startswith("https://")}
        for target in sorted(targets):
            if any(host in target for host in self.SKIP):
                continue
            with self.subTest(target=target):
                request = urllib.request.Request(target, headers={"User-Agent": "link-check"})
                with urllib.request.urlopen(request, timeout=20) as response:
                    self.assertLess(response.status, 400)


if __name__ == "__main__":
    unittest.main()
