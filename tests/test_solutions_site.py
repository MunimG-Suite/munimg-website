"""Check the MunimG Solutions home page and product pages without extra packages."""

import hashlib
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from urllib.parse import parse_qs, urlsplit


ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / "index.html"
ERP = ROOT / "erp/index.html"
COMING_SOON = (ROOT / "danta/index.html", ROOT / "seva-diary/index.html", ROOT / "ud/index.html")
PAGES = (HOME, ERP) + COMING_SOON
ADDRESSES = ("/", "/erp/", "/danta/", "/seva-diary/", "/ud/")
PRODUCT_LINKS = ["/erp/", "/vikri/", "/danta/", "/seva-diary/", "/ud/"]
PHONE = "+919225252566"
DOWNLOADS = {
    "https://github.com/MunimG-Suite/MunimG-Releases/releases/download/v1.4.4/MunimG.ERP-1.4.4.msi",
    "https://github.com/MunimG-Suite/MunimG-Releases/releases/download/v1.2.1%2B22/MunimG.ERP-1.2.1.apk",
}
INSTALLER = r"(?i)\.(apk|aab|msi|exe)(?:\?|$)|play\.google\.com"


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
        if tag == "a" and "phone" in (attrs.get("class") or "").split():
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

    def links(self):
        return [attrs["href"] for attrs in self.elements("a")]

    def ids(self):
        return [attrs["id"] for _, attrs in self.tags if "id" in attrs]


class SolutionsSiteTest(unittest.TestCase):
    def test_stylesheet_version_matches_current_content(self):
        stylesheet = ROOT / "assets/site.css"
        version = hashlib.sha256(stylesheet.read_text(encoding="utf-8").encode()).hexdigest()[:12]
        for path in PAGES:
            local_styles = [urlsplit(link["href"]) for link in Page(path).elements("link")
                            if link.get("rel") == "stylesheet"
                            and urlsplit(link["href"]).path == "/assets/site.css"]
            self.assertEqual(len(local_styles), 1, str(path))
            self.assertEqual(parse_qs(local_styles[0].query), {"v": [version]}, str(path))

    def test_pages_have_one_heading_and_their_own_canonical_url(self):
        for path, address in zip(PAGES, ADDRESSES):
            page = Page(path)
            self.assertEqual(len(page.elements("h1")), 1, str(path))
            self.assertEqual(len(page.elements("main")), 1, str(path))
            canonicals = [link["href"] for link in page.elements("link") if link.get("rel") == "canonical"]
            self.assertEqual(canonicals, ["https://munimg.net" + address], str(path))

    def test_local_links_assets_and_fragments_exist(self):
        for path in PAGES:
            page = Page(path)
            ids = page.ids()
            self.assertEqual(len(ids), len(set(ids)), f"Duplicate IDs in {path}")
            for _, attrs in page.tags:
                href = attrs.get("href") or attrs.get("src")
                if not href:
                    continue
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                if not url.path:
                    self.assertIn(url.fragment, ids, f"Missing {href} in {path}")
                    continue
                target = ROOT / url.path.lstrip("/") if url.path.startswith("/") else path.parent / url.path
                if target.is_dir():
                    target /= "index.html"
                self.assertTrue(target.is_file(), f"Missing {href} in {path}")
                if url.fragment and target.suffix == ".html":
                    self.assertIn(url.fragment, Page(target).ids(), f"Missing {href} in {path}")

    def test_contact_links_use_the_confirmed_number(self):
        for path in PAGES:
            page = Page(path)
            phone_links = 0
            whatsapp_links = 0
            for href in page.links():
                if href.startswith("tel:"):
                    self.assertEqual(href, "tel:" + PHONE, str(path))
                    phone_links += 1
                if urlsplit(href).hostname == "wa.me":
                    self.assertEqual(urlsplit(href).path, "/919225252566", str(path))
                    self.assertIn("text", parse_qs(urlsplit(href).query), str(path))
                    whatsapp_links += 1
            self.assertEqual(phone_links, 1, str(path))
            self.assertGreaterEqual(whatsapp_links, 1, str(path))
            self.assertEqual("".join(page.phone_text), "+91 92 25 25 25 66", str(path))

    def test_home_lists_the_five_products_in_order(self):
        page = Page(HOME)
        rows = [attrs["href"] for attrs in page.elements("a")
                if "row" in (attrs.get("class") or "").split()]
        self.assertEqual(rows, PRODUCT_LINKS)
        text = " ".join(page.text)
        self.assertEqual(text.count("Available"), 1)
        self.assertEqual(text.count("Coming soon"), 4)

    def test_every_page_links_to_every_product(self):
        for path in PAGES:
            self.assertLessEqual(set(PRODUCT_LINKS), set(Page(path).links()), str(path))

    def test_only_the_erp_page_offers_downloads(self):
        erp_links = Page(ERP).links()
        self.assertEqual({href for href in erp_links if re.search(INSTALLER, href)}, DOWNLOADS)
        for path in (HOME,) + COMING_SOON:
            for href in Page(path).links():
                self.assertNotRegex(href, INSTALLER, str(path))
        for path in COMING_SOON:
            self.assertEqual(" ".join(Page(path).text).count("Coming soon"), 1, str(path))

    def test_pages_need_no_script_and_have_no_forms(self):
        for path in PAGES:
            page = Page(path)
            for tag in ("script", "iframe", "form", "button"):
                self.assertFalse(page.elements(tag), f"{tag} in {path}")

    def test_build_script_publishes_the_site_folders(self):
        source = (ROOT / "scripts/build_public_site.mjs").read_text(encoding="utf-8")
        match = re.search(r"const directories=\[([^\]]*)\]", source)
        self.assertIsNotNone(match)
        published = set(re.findall(r"'([^']+)'", match.group(1)))
        for folder in ("assets", "erp", "danta", "seva-diary", "ud", "vikri"):
            self.assertIn(folder, published)

    def test_visible_copy_has_no_draft_words(self):
        for path in PAGES:
            text = " ".join(Page(path).text).lower()
            self.assertNotRegex(text, r"\b(?:mockup|preview|todo|lorem)\b", str(path))


if __name__ == "__main__":
    unittest.main()
