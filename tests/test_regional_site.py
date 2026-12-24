"""Check the public-page and app-support boundaries without extra packages."""

import hashlib
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from urllib.parse import parse_qs, urlsplit
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
PAGES = (ROOT / "vikri/index.html", ROOT / "regional/support/index.html", ROOT / "vikri/support/index.html")
PHONE = "+919225252566"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.tags = []
        self.text = []
        self.phone_text = []
        self.in_phone = False
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if tag == "a" and "contact-number" in attrs.get("class", "").split():
            self.in_phone = True

    def handle_endtag(self, tag):
        if tag == "a":
            self.in_phone = False

    def handle_data(self, data):
        self.text.append(data)
        if self.in_phone:
            self.phone_text.append(data)

    def elements(self, tag):
        return [attrs for name, attrs in self.tags if name == tag]


class RegionalSiteTest(unittest.TestCase):
    def test_stylesheet_version_matches_current_content(self):
        for path in PAGES:
            href = "/vikri/home.css" if path == PAGES[0] else "/regional/styles.css"
            stylesheet = ROOT / href.lstrip("/")
            version = hashlib.sha256(stylesheet.read_text(encoding="utf-8").encode()).hexdigest()[:12]
            local_styles = [urlsplit(link["href"]) for link in Page(path).elements("link")
                            if link.get("rel") == "stylesheet"
                            and urlsplit(link["href"]).path == href]
            self.assertEqual(len(local_styles), 1)
            self.assertEqual(parse_qs(local_styles[0].query), {"v": [version]})

    def test_app_support_cannot_lead_to_sales(self):
        page = Page(PAGES[1])
        allowed = {
            "#main",
            "tel:" + PHONE,
            "https://wa.me/919225252566?text=Hello%2C%20I%20need%20help%20with%20Vikri.",
        }
        self.assertEqual({a["href"] for a in page.elements("a")}, allowed)
        self.assertNotRegex(" ".join(page.text).lower(), r"₹|\b(?:plans?|prices?|buy|purchase|subscribe|checkout|upgrade)\b")
        for forbidden_tag in ("script", "iframe", "form"):
            self.assertFalse(page.elements(forbidden_tag), forbidden_tag)
        self.assertFalse([a for a in page.elements("meta") if a.get("http-equiv", "").lower() == "refresh"])

    def test_contact_links_use_the_confirmed_number(self):
        for path in PAGES:
            page = Page(path)
            phone_links = 0
            for link in page.elements("a"):
                href = link["href"]
                if href.startswith("tel:"):
                    self.assertEqual(href, "tel:" + PHONE)
                    phone_links += 1
                if urlsplit(href).hostname == "wa.me":
                    self.assertEqual(urlsplit(href).path, "/919225252566")
                    self.assertIn("text", parse_qs(urlsplit(href).query))
            self.assertEqual(phone_links, 1 if path == PAGES[0] else 2)
            self.assertEqual("".join(page.phone_text), "+91 92 25 25 25 66")

    def test_downloads_use_the_live_release_service(self):
        page = Page(PAGES[0])
        self.assertFalse(page.elements("button"))
        downloads = [a["href"].split("/")[-1] for a in page.elements("a")
                     if "/app-releases/download/" in a["href"]]
        self.assertCountEqual(downloads, ["android", "windows"])
        for link in page.elements("a"):
            self.assertNotRegex(link["href"], r"(?i)\.(apk|aab|msi|exe)(?:\?|$)|play\.google\.com")

    def test_browser_uses_one_address_and_explains_the_device_slot(self):
        page = Page(PAGES[0])
        links = [a for a in page.elements("a")
                 if urlsplit(a["href"]).hostname == "vikri.munimg.net"]
        self.assertEqual(len(links), 1)
        self.assertEqual(links[0]["href"], "https://vikri.munimg.net/")
        self.assertEqual(links[0]["aria-describedby"], "browser-note")
        self.assertIn("Open in browser", " ".join(page.text))
        self.assertRegex(PAGES[0].read_text(encoding="utf-8"),
                         r'id="browser-note">Uses one paid device slot\. Excludes ₹99 Offline\.</p>')
        for path in PAGES[1:]:
            self.assertFalse(any(urlsplit(a["href"]).hostname == "vikri.munimg.net"
                                 for a in Page(path).elements("a")))

    def test_plans_keep_the_five_public_prices(self):
        text = " ".join(Page(PAGES[0]).text)
        for price in ("₹99 ", "₹999", "₹1,999", "₹2,999", "₹3,999"):
            self.assertIn(price, text)

    def test_click_comparison_shows_counts_and_the_counting_rule(self):
        page = Page(PAGES[0])
        text = " ".join(" ".join(page.text).split())
        self.assertIn("Add all 8 types Other apps 25+ Vikri 11", text)
        self.assertIn("Bill all 8 types Other apps 18+ Vikri 10", text)
        self.assertIn("Each tap counts as one click. Typing is excluded.", text)
        self.assertIn("Counts for other apps are estimates.", text)

    def test_no_walkthrough_or_retired_screenshot_files(self):
        for path in (PAGES[0], ROOT / "regional/index.html"):
            page = Page(path)
            self.assertFalse(page.elements("script"))
            self.assertFalse(page.elements("dialog"))
            self.assertTrue(all(img["src"] == "/regional/images/vikri-lockup-on-dark.svg"
                                for img in page.elements("img")))
            self.assertNotRegex(path.read_text(encoding="utf-8"),
                                r"options-(?:windows|phone)|data-demo|shot-window|shot-phone|pay-head")
        for folder in ("regional", "vikri"):
            for name in ("options-phone.png", "options-windows.png"):
                self.assertFalse((ROOT / folder / "images" / name).exists())
        rules = (ROOT / "_redirects").read_text(encoding="utf-8").splitlines()
        for name in ("options-phone.png", "options-windows.png"):
            self.assertIn(f"/regional/images/{name} /vikri/ 301", rules)
        legacy = Page(ROOT / "regional/index.html")
        self.assertEqual([a["href"] for a in legacy.elements("a")], ["/vikri/"])

    def test_local_links_assets_and_fragments_exist(self):
        for path in PAGES:
            page = Page(path)
            ids = [attrs["id"] for _, attrs in page.tags if "id" in attrs]
            self.assertEqual(len(ids), len(set(ids)), "Duplicate IDs")
            for tag, attrs in page.tags:
                href = attrs.get("href") or attrs.get("src")
                if not href:
                    continue
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                if not url.path:
                    self.assertIn(url.fragment, ids)
                    continue
                target = ROOT / url.path.lstrip("/") if url.path.startswith("/") else path.parent / url.path
                if target.is_dir():
                    target /= "index.html"
                self.assertTrue(target.is_file(), f"Missing {href} in {path}")
                if tag == "use":
                    icon_ids = {element.get("id") for element in ET.parse(target).iter()}
                    self.assertIn(url.fragment, icon_ids)

    def test_visible_copy_has_no_removed_claims_or_preview_text(self):
        for path in PAGES:
            text = " ".join(Page(path).text)
            self.assertNotRegex(text.lower(), r"\b(?:tablet|b2b|b2c|mockup|preview|todo|fastest)\b|formerly|munimg erp regional")

    def test_pages_have_one_heading_and_their_own_canonical_url(self):
        for path, suffix in zip(PAGES, ("/vikri/", "/regional/support/", "/vikri/support/")):
            page = Page(path)
            self.assertEqual(len(page.elements("h1")), 1)
            self.assertEqual(len(page.elements("main")), 1)
            canonicals = [link["href"] for link in page.elements("link") if link.get("rel") == "canonical"]
            self.assertEqual(canonicals, ["https://munimg.net" + suffix])


if __name__ == "__main__":
    unittest.main()
