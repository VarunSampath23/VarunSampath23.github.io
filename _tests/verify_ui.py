"""Use a real browser to check the compiled site's primary academic pages."""

import functools
import http.server
import pathlib
import shutil
import sys
import threading
from urllib.parse import urljoin

from playwright.sync_api import sync_playwright


SITE = pathlib.Path(sys.argv[1]).resolve()
OUTPUT = pathlib.Path(sys.argv[2])
OUTPUT.mkdir(parents=True, exist_ok=True)
CV_PATH = "/assets/pdf/Varun_Resume_PhD.pdf"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


handler = functools.partial(QuietHandler, directory=str(SITE))
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
base_url = f"http://127.0.0.1:{server.server_port}/"


def check_width(page, name):
    dimensions = page.evaluate(
        "() => ({ content: document.documentElement.scrollWidth, viewport: innerWidth })"
    )
    assert dimensions["content"] <= dimensions["viewport"] + 1, (
        f"{name} overflows horizontally: {dimensions}"
    )


def screenshot(page, name, full_page=False):
    page.screenshot(path=OUTPUT / f"{name}.png", full_page=full_page, animations="disabled")


def check_primary_page(page, path, name):
    result = page.goto(urljoin(base_url, path), wait_until="networkidle")
    assert result and result.ok, f"{name}: navigation failed"
    assert page.locator("main h1").count() == 1, f"{name}: missing primary heading"
    assert page.locator("nav a[aria-current=page]").count() <= 1, f"{name}: invalid current-page state"
    assert page.locator(f'nav a[href="{CV_PATH}"]').count() == 1, f"{name}: CV link missing"
    assert page.locator("main").is_visible(), f"{name}: content not visible"
    check_width(page, name)


def check_abstract(page, name):
    details = page.locator(".paper details").first
    assert details.count() == 1, f"{name}: abstract missing"
    summary = details.locator("summary")
    assert summary.is_visible() and details.get_attribute("open") is None, f"{name}: abstract initially expanded"
    summary.focus()
    summary.press("Enter")
    assert details.get_attribute("open") is not None, f"{name}: keyboard disclosure failed"
    assert details.locator("p").first.is_visible(), f"{name}: abstract not visible"
    check_width(page, name + " expanded")
    if name in ("desktop", "mobile"):
        screenshot(page, name + "-abstract", full_page=True)
    summary.press("Enter")
    assert details.get_attribute("open") is None, f"{name}: abstract did not close"


def check_news_scroll(page, name):
    pane = page.locator(".news-scroll")
    assert pane.count() == 1, f"{name}: scrollable news region missing"
    size = pane.evaluate("(element) => ({ total: element.scrollHeight, visible: element.clientHeight })")
    assert size["total"] > size["visible"], f"{name}: news is not scrollable"
    pane.evaluate("(element) => { element.scrollTop = element.scrollHeight; }")
    assert pane.evaluate("(element) => element.scrollTop") > 0, f"{name}: news does not scroll"
    pane.evaluate("(element) => { element.scrollTop = 0; }")


try:
    with sync_playwright() as playwright:
        executable = shutil.which("google-chrome") or shutil.which("google-chrome-stable")
        browser = playwright.chromium.launch(headless=True, executable_path=executable)
        cases = [
            ("desktop", 1440, 1000, "light"),
            ("mobile", 390, 844, "light"),
            ("narrow", 320, 800, "light"),
            ("dark", 1280, 900, "dark"),
        ]
        for name, width, height, color_scheme in cases:
            context = browser.new_context(
                viewport={"width": width, "height": height}, color_scheme=color_scheme, device_scale_factor=1
            )
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            check_primary_page(page, "", name + " home")
            assert page.locator(".portrait img").evaluate(
                "(image) => image.complete && image.naturalWidth > 0"
            ), f"{name}: portrait failed to load"
            selected = page.locator(".paper").count()
            assert selected > 0, f"{name}: selected papers missing"
            screenshot(page, name + "-home")
            if name in ("desktop", "mobile"):
                screenshot(page, name + "-full-home", full_page=True)
            check_news_scroll(page, name)
            check_abstract(page, name)
            page.locator('nav a[href="/publications/"]').click()
            assert page.url.endswith("/publications/"), f"{name}: publication navigation failed"
            check_primary_page(page, "publications/", name + " publications")
            assert page.locator(".paper").count() >= selected
            for paper in page.locator(".paper").all():
                assert paper.locator(".links a").count() > 0, f"{name}: missing paper links"
            if name in ("desktop", "mobile"):
                screenshot(page, name + "-publications", full_page=True)
            check_primary_page(page, "news/", name + " news")
            if name in ("desktop", "mobile"):
                screenshot(page, name + "-news", full_page=True)
            cv = context.request.get(urljoin(base_url, CV_PATH))
            assert cv.ok and cv.body().startswith(b"%PDF-"), f"{name}: CV PDF failed"
            assert not errors, f"{name}: browser errors {errors}"
            context.close()
            print(f"PASS {name} {width}x{height}: layout, navigation, abstracts, news, portrait, PDF")
        browser.close()
finally:
    server.shutdown()
    server.server_close()
