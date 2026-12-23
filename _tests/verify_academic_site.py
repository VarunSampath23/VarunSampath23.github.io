"""Smoke-test generated Jekyll pages before the GitHub Pages deployment."""

from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import sys


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.tags = Counter()
        self.classes = Counter()
        self.hrefs = []
        self.meta = {}
        self.canonicals = []
        self.ids = set()
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags[tag] += 1
        self.classes.update(attrs.get("class", "").split())
        if tag == "a" and attrs.get("href"):
            self.hrefs.append(attrs["href"])
        if tag == "meta" and attrs.get("http-equiv"):
            self.meta[attrs["http-equiv"].lower()] = attrs.get("content", "")
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs.get("href"))
        if attrs.get("id"):
            self.ids.add(attrs["id"])


site = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
cv_href = "/assets/pdf/Varun_Resume_PhD.pdf"
cv_file = site / cv_href.lstrip("/")
assert cv_file.is_file() and cv_file.read_bytes().startswith(b"%PDF-"), "CV PDF missing or invalid"

home = Page(site / "index.html")
publications = Page(site / "publications" / "index.html")
news = Page(site / "news" / "index.html")
cv_redirect = Page(site / "cv" / "index.html")

for page in (home, publications, news):
    assert page.tags["h1"] == 1, "Expected a single primary heading"
    assert cv_href in page.hrefs, "Direct CV link missing"
    assert any(url.startswith("https://varunsampath23.github.io") for url in page.canonicals), "Incorrect canonical URL"

assert home.classes["paper"] > 0, "No selected publications rendered"
assert publications.classes["paper"] >= home.classes["paper"], "Publication archive incomplete"
assert home.tags["details"] > 0 and publications.tags["details"] >= home.tags["details"], "Expandable abstracts missing"
assert home.classes["news-scroll"] > 0 and home.tags["time"] > 0, "Scrollable news missing"
assert news.tags["time"] >= home.tags["time"], "News archive incomplete"
assert cv_href in cv_redirect.hrefs and cv_href in cv_redirect.meta.get("refresh", ""), "Legacy CV redirect broken"

for href in home.hrefs + news.hrefs:
    if href.startswith("/publications/#"):
        assert href.split("#", 1)[1] in publications.ids, f"Missing publication anchor: {href}"

print("Academic pages, publications, abstracts, news, and CV smoke tests passed.")
