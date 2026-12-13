#!/usr/bin/env python3
"""Static checks for the Sussex Cheese Rolling Society site.

Run from the repository root:
    python scripts/check_site.py

No third-party dependencies. Exits non-zero if a check fails.
"""

from __future__ import annotations

import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
BASE_PATH = "/sussex-cheese-rolling/"
SITE = "https://jungleberi.github.io/sussex-cheese-rolling/"
EXCLUDE_DIRS = {".git", "docs", "scripts", ".github"}


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title = ""
        self._in_title = False
        self.h1_count = 0
        self.ids: set[str] = set()
        self.meta: dict[str, str] = {}
        self.links: list[tuple[str, str]] = []
        self.images: list[dict[str, str | None]] = []
        self.has_main = False
        self.has_skip = False
        self.text_parts: list[str] = []
        self._skip_depth = 0
        self._in_footer = False
        self.footer_text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_d = {k.lower(): (v if v is not None else "") for k, v in attrs}
        if "id" in attrs_d:
            self.ids.add(attrs_d["id"])
        if tag == "title":
            self._in_title = True
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "main" and attrs_d.get("id") == "main":
            self.has_main = True
        elif tag == "a" and attrs_d.get("href") == "#main":
            self.has_skip = True
        elif tag == "meta":
            name = attrs_d.get("name") or attrs_d.get("property")
            if name and attrs_d.get("content") is not None:
                self.meta[name.lower()] = attrs_d["content"]
        elif tag == "link" and attrs_d.get("href"):
            self.links.append((attrs_d.get("rel", ""), attrs_d["href"]))
        elif tag == "img":
            self.images.append(attrs_d)
            if attrs_d.get("src"):
                self.links.append(("src", attrs_d["src"]))
        elif tag in {"script", "img"} and attrs_d.get("src"):
            self.links.append(("src", attrs_d["src"]))
        if tag == "a" and attrs_d.get("href"):
            self.links.append(("a", attrs_d["href"]))
        if tag == "footer":
            self._in_footer = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        elif tag == "footer":
            self._in_footer = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data
        if self._in_footer:
            self.footer_text.append(data)
        self.text_parts.append(data)


def html_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*.html"):
        if any(part in EXCLUDE_DIRS for part in path.relative_to(ROOT).parts):
            continue
        files.append(path)
    return sorted(files)


def local_target(source: Path, href: str) -> Path | None:
    if not href:
        return None
    if href.startswith(("mailto:", "tel:", "javascript:", "data:")):
        return None
    if href.startswith("#"):
        return None
    split = urlsplit(href)
    if split.scheme in {"http", "https"}:
        if not split.path.startswith(BASE_PATH):
            return None
        rel = split.path[len(BASE_PATH):]
        target = ROOT / rel
    elif split.path.startswith(BASE_PATH):
        target = ROOT / split.path[len(BASE_PATH):]
    elif href.startswith("/"):
        return None
    else:
        target = source.parent / split.path
    if split.path.endswith("/") or target.is_dir():
        target = target / "index.html"
    return target


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    pages: dict[Path, PageParser] = {}

    for path in html_files():
        parser = PageParser()
        parser.feed(path.read_text(encoding="utf-8"))
        pages[path] = parser
        rel = path.relative_to(ROOT).as_posix()

        if not parser.title.strip():
            errors.append(f"{rel}: missing <title>")
        if not parser.meta.get("description"):
            errors.append(f"{rel}: missing meta description")
        if not parser.meta.get("og:title"):
            errors.append(f"{rel}: missing og:title")
        if not parser.meta.get("og:image"):
            errors.append(f"{rel}: missing og:image")
        if parser.h1_count != 1:
            errors.append(f"{rel}: expected exactly one <h1>, found {parser.h1_count}")
        if not parser.has_main:
            errors.append(f"{rel}: missing <main id=\"main\">")
        if not parser.has_skip:
            errors.append(f"{rel}: missing skip link to #main")

        canonical = ""
        for rel_attr, href in parser.links:
            if rel_attr == "canonical":
                canonical = href
                break
        if rel != "404.html" and not canonical.startswith(SITE):
            errors.append(f"{rel}: canonical URL is not {SITE} (got {canonical!r})")
        if rel == "404.html" and "noindex" not in parser.meta.get("robots", ""):
            warnings.append(f"{rel}: 404 page has no noindex robots meta")

        footer = " ".join(parser.footer_text).lower()
        if rel != "404.html" and "unincorporated association" not in footer:
            errors.append(f"{rel}: footer disclaimer missing")

        for img in parser.images:
            src = img.get("src", "")
            if "alt" not in img:
                errors.append(f"{rel}: image {src!r} has no alt attribute")
            if not img.get("width") or not img.get("height"):
                errors.append(f"{rel}: image {src!r} has no width/height")

        for kind, href in parser.links:
            if kind == "canonical" or not href:
                continue
            target = local_target(path, href)
            if target is not None and not target.exists():
                errors.append(f"{rel}: broken local link {href!r} -> {target.relative_to(ROOT)}")

        # Check same-page and cross-page anchors.
        for kind, href in parser.links:
            if kind not in {"a", "canonical"} or not href or href.startswith(("http", "mailto:", "tel:")):
                continue
            if "#" not in href:
                continue
            base, _, anchor = href.partition("#")
            if not anchor:
                continue
            if base:
                target = local_target(path, base)
                if target is None or not target.exists():
                    continue
                target_parser = pages.get(target)
                if target_parser is None:
                    target_parser = PageParser()
                    target_parser.feed(target.read_text(encoding="utf-8"))
                    pages[target] = target_parser
            else:
                target_parser = parser
            if anchor not in target_parser.ids:
                errors.append(f"{rel}: link {href!r} points to missing id #{anchor}")

    # Required root files.
    for name in ["index.html", "404.html", "robots.txt", "sitemap.xml", "site.webmanifest", ".nojekyll"]:
        if not (ROOT / name).exists():
            errors.append(f"missing required root file: {name}")

    # Sitemap pages must exist.
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8") if (ROOT / "sitemap.xml").exists() else ""
    for loc in re.findall(r"<loc>(.*?)</loc>", sitemap):
        split = urlsplit(loc)
        if split.path.startswith(BASE_PATH):
            target = ROOT / split.path[len(BASE_PATH):]
            if split.path.endswith("/"):
                target = target / "index.html"
            if not target.exists():
                errors.append(f"sitemap: {loc} has no local file")

    # No insecure internal links in HTML.
    for path in html_files():
        text = path.read_text(encoding="utf-8")
        for match in re.findall(r'https?://[^\s"\'<>]+', text):
            if match.startswith("http://") and "jungleberi.github.io" in match:
                errors.append(f"{path.relative_to(ROOT)}: insecure internal URL {match}")

    print(f"Checked {len(pages)} HTML pages.")
    for warning in warnings:
        print(f"WARN  {warning}")
    if errors:
        for error in errors:
            print(f"FAIL  {error}")
        print(f"\n{len(errors)} error(s).")
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
