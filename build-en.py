"""Generează en.html (versiunea în engleză) din index.html.

Rulează după fiecare modificare a lui index.html:
    python build-en.py

Pagina în engleză are același conținut, dar pornește în engleză și are
titlul, descrierea și adresa proprii, ca Google să o arate turiștilor străini.
Textele în engleză pentru Google se iau din SEO_EN (în <script>, jos, în index.html).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://andreijoldes.github.io/mt-apartment/"


def esc(text):
    return text.replace("&", "&amp;").replace('"', "&quot;")


def main():
    src = (ROOT / "index.html").read_text(encoding="utf-8")

    block = re.search(r"var SEO_EN = \{(.*?)\};", src, re.S)
    if not block:
        sys.exit("Nu găsesc SEO_EN în index.html")
    en = dict(re.findall(r'(\w+):\s*"((?:[^"\\]|\\.)*)"', block.group(1)))

    out = src

    def swap(pattern, repl):
        nonlocal out
        out, n = re.subn(pattern, repl, out, count=1, flags=re.S)
        if n != 1:
            sys.exit(f"Nu găsesc în index.html: {pattern}")

    swap(r'<html lang="ro" data-lang="ro">', '<html lang="en" data-lang="en">')
    swap(r"<title>(.*?)</title>",
         lambda m: f'<title data-ro="{m.group(1)}">{esc(en["title"])}</title>')
    for attr, key in (('name="description"', "description"),
                      ('property="og:title"', "ogTitle"),
                      ('property="og:description"', "ogDescription")):
        swap(rf'<meta {attr} content="([^"]*)">',
             lambda m, k=key, a=attr: f'<meta {a} content="{esc(en[k])}" data-ro="{m.group(1)}">')
    swap(r'<meta property="og:locale" content="ro_RO">', '<meta property="og:locale" content="en_GB">')
    swap(rf'<link rel="canonical" href="{re.escape(SITE)}">', f'<link rel="canonical" href="{SITE}en.html">')
    swap(rf'<meta property="og:url" content="{re.escape(SITE)}">', f'<meta property="og:url" content="{SITE}en.html">')

    note = ("<!-- GENERAT AUTOMAT din index.html de build-en.py – nu modifica aici,\n"
            "     modifică index.html și rulează: python build-en.py -->\n")
    out = out.replace("<!DOCTYPE html>\n", "<!DOCTYPE html>\n" + note, 1)

    (ROOT / "en.html").write_text(out, encoding="utf-8", newline="")
    print("en.html generat:", en["title"])


if __name__ == "__main__":
    main()
