"""Check the MunimG Solutions home page and product pages without extra packages."""

import hashlib
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from urllib.parse import parse_qs, urlsplit


ROOT = Path(__file__).resolve().parents[1]
STYLESHEET = ROOT / "assets/site.css"
HOME = ROOT / "index.html"
ERP = ROOT / "erp/index.html"
COMING_SOON = (ROOT / "danta/index.html", ROOT / "seva-diary/index.html", ROOT / "ud/index.html")
PAGES = (HOME, ERP) + COMING_SOON
ADDRESSES = ("/", "/erp/", "/danta/", "/seva-diary/", "/ud/")
PRODUCT_LINKS = ["/danta/", "/vikri/", "/erp/", "/seva-diary/", "/ud/"]
PHONE = "+919225252566"
DOWNLOADS = {
    "https://github.com/MunimG-Suite/MunimG-Releases/releases/download/v1.5.0/MunimG.ERP-1.5.0.msi",
    "https://github.com/MunimG-Suite/MunimG-Releases/releases/download/android-direct-v1.0.0-build1/MunimG-ERP-1.0.0-build1-arm64-v8a.apk",
}
INSTALLER = r"(?i)\.(apk|aab|msi|exe)(?:\?|$)|play\.google\.com"
# The only other websites a page may load from: Google Fonts.
FONT_HOSTS = {"fonts.googleapis.com", "fonts.gstatic.com"}
# Elements that never have an end tag.
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


def classes(attrs):
    return (attrs.get("class") or "").split()


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.tags = []
        self.text = []
        self.phone_text = []
        self.in_phone = False
        self.open = []    # (tag, attrs) of the elements around the current point
        self.pieces = []  # (elements around it, words) for each piece of text
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if tag == "a" and "phone" in (attrs.get("class") or "").split():
            self.in_phone = True
        if tag not in VOID_TAGS:
            self.open.append((tag, attrs))

    def handle_endtag(self, tag):
        if tag == "a":
            self.in_phone = False
        for index in range(len(self.open) - 1, -1, -1):
            if self.open[index][0] == tag:
                del self.open[index:]
                break

    def handle_data(self, data):
        self.text.append(data)
        if data.strip():
            self.pieces.append((tuple(self.open), data.strip()))
        if self.in_phone:
            self.phone_text.append(data)

    def elements(self, tag):
        return [attrs for name, attrs in self.tags if name == tag]

    def links(self):
        return [attrs["href"] for attrs in self.elements("a")]

    def ids(self):
        return [attrs["id"] for _, attrs in self.tags if "id" in attrs]

    def text_of(self, element):
        """The words inside one element, given by its attributes from elements()."""
        return " ".join(words for around, words in self.pieces
                        if any(attrs is element for _, attrs in around))

    def texts_in(self, name, tag):
        """The words of each <tag> inside an element with the class `name`, in page order."""
        return [words for around, words in self.pieces
                if around and around[-1][0] == tag
                and any(name in classes(attrs) for _, attrs in around)]


class SolutionsSiteTest(unittest.TestCase):
    def test_stylesheet_version_matches_current_content(self):
        version = hashlib.sha256(STYLESHEET.read_text(encoding="utf-8").encode()).hexdigest()[:12]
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
                # Drawings point at their colour fades with url(#id).
                for value in attrs.values():
                    for name in re.findall(r"url\(#([^)]+)\)", value or ""):
                        self.assertIn(name, ids, f"Missing url(#{name}) in {path}")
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
        self.assertEqual(text.count("Available"), 2)
        self.assertEqual(text.count("Coming soon"), 3)
        vikri = next(row for row in page.elements("a") if row.get("href") == "/vikri/" and "row" in classes(row))
        self.assertIn("Available", page.text_of(vikri))

    def test_every_page_links_to_every_product(self):
        for path in PAGES:
            self.assertLessEqual(set(PRODUCT_LINKS), set(Page(path).links()), str(path))

    def test_top_bar_has_one_plain_link_and_one_navy_button(self):
        for path in PAGES:
            page = Page(path)
            nav = [(attrs.get("class"), attrs["href"], page.text_of(attrs)) for attrs in page.elements("a")
                   if attrs.get("class") in ("wide", "pill")]
            if path == HOME:
                expected = [("wide", "#products", "Products"), ("pill", "#contact", "Contact")]
            else:
                expected = [("wide", "#contact", "Contact"), ("pill", "/#products", "All products")]
            self.assertEqual(nav, expected, str(path))

    def test_vikri_buttons_download_the_correct_build(self):
        page = Page(ROOT / "vikri/index.html")
        base = "https://auezdqvjpeohlaxzulxj.supabase.co/functions/v1/app-releases/download/"
        buttons = [(page.text_of(link), link["href"]) for link in page.elements("a")
                   if page.text_of(link) in ("Download for Android", "Download for Windows")]
        self.assertCountEqual(buttons, [
            ("Download for Android", base + "android"),
            ("Download for Windows", base + "windows"),
        ])
        self.assertNotIn("Coming soon on Android and Windows", " ".join(page.text))

    def test_erp_downloads_and_coming_soon_pages(self):
        erp_links = Page(ERP).links()
        text = " ".join(Page(ERP).text)
        self.assertIn("Version 1.5.0", text)
        self.assertIn("Download for Windows", text)
        self.assertIn("Download for Android", text)
        self.assertIn("Version 1.0.0 \u00b7 Build 1 \u00b7 ARM64", text)
        self.assertIn("On an Android phone", text)
        self.assertIn("64-bit Android (ARM64)", text)
        self.assertEqual(len([url for url in erp_links if url.endswith(".apk")]), 1)
        home = Page(HOME)
        row = next(a for a in home.elements("a") if a.get("href") == "/erp/" and "row" in classes(a))
        self.assertIn("Windows", home.text_of(row))
        self.assertIn("Android", home.text_of(row))
        self.assertEqual({href for href in erp_links if re.search(INSTALLER, href)}, DOWNLOADS)
        for path in (HOME,) + COMING_SOON:
            for href in Page(path).links():
                self.assertNotRegex(href, INSTALLER, str(path))
        for path in COMING_SOON:
            page = Page(path)
            labels = page.texts_in("runs-on", "small")
            self.assertTrue(labels, str(path))
            # "Coming soon" is only on the labels that say where the app will run.
            self.assertEqual(" ".join(page.text).count("Coming soon"), len(labels), str(path))

    def test_coming_soon_pages_show_the_same_platforms_as_the_home_page(self):
        home_runs = {}
        for around, words in Page(HOME).pieces:
            if around and "runs" in classes(around[-1][1]):
                row = next(attrs for _, attrs in around if "row" in classes(attrs))
                home_runs[row["href"]] = words.split(", ")
        for path in COMING_SOON:
            page = Page(path)
            platforms = home_runs["/" + path.parent.name + "/"]
            self.assertEqual(page.texts_in("runs-on", "b"), platforms, str(path))
            self.assertEqual(page.texts_in("runs-on", "small"), ["Coming soon"] * len(platforms), str(path))

    def test_each_page_has_its_photo(self):
        stylesheet = STYLESHEET.read_text(encoding="utf-8")
        for path in PAGES:
            bodies = Page(path).elements("body")
            self.assertEqual(len(bodies), 1, str(path))
            names = classes(bodies[0])
            self.assertEqual(len(names), 1, str(path))
            rule = r"\." + re.escape(names[0]) + r"(?![\w-])[^{}]*\{[^}]*--photo:\s*url\("
            self.assertRegex(stylesheet, rule, str(path))

    def test_photos_and_pictures_load_from_this_site(self):
        stylesheet = STYLESHEET.read_text(encoding="utf-8")
        self.assertNotRegex(stylesheet, r"(?i)https?://")
        addresses = re.findall(r"url\(\s*['\"]?([^'\")\s]+)", stylesheet)
        self.assertTrue(addresses)
        for address in addresses:
            url = urlsplit(address)
            self.assertFalse(url.scheme or url.netloc, address)
            self.assertTrue(url.path.startswith("/"), address)
            self.assertTrue((ROOT / url.path.lstrip("/")).is_file(), address)
        for path in PAGES:
            for tag, attrs in Page(path).tags:
                if tag in ("a", "meta"):
                    continue  # a link the visitor chooses to open, or a line for search engines
                for name, value in attrs.items():
                    if name.startswith("xmlns"):
                        continue
                    for address in re.findall(r"(?:https?:)?//[^\s\"')]+", value or ""):
                        host = urlsplit(address).hostname
                        allowed = tag == "link" and (attrs.get("rel") == "canonical" or host in FONT_HOSTS)
                        self.assertTrue(allowed, f"{address} in {path}")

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

    def test_stylesheet_has_no_draft_words(self):
        self.assertNotRegex(STYLESHEET.read_text(encoding="utf-8").lower(), r"\b(?:mockup|preview|todo|lorem)\b")


if __name__ == "__main__":
    unittest.main()
