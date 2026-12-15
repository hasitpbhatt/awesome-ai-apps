"""Blocking checks for hand-written content in README.md and CONTRIBUTING.md."""

import re
import unittest
from urllib.parse import parse_qs, urlparse

from scripts.readme_stats import ROOT, categories_and_entries, readme_text

README = readme_text()
CONTRIBUTING = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")

ENTRY_LINE = re.compile(r"^- \*\*\[([^\]]+)\]\(([^)]+)\)\*\*: (.+)$")
SHORTENER_HOSTS = ("bit.ly", "tinyurl.com", "t.co", "rb.gy", "is.gd", "shorturl.at")
TRACKING_PARAM_NAMES = ("ref", "referral", "affiliate", "aff")


class ReadmeTests(unittest.TestCase):
    def test_contributing_category_table_matches_readme(self):
        categories, _ = categories_and_entries(README)
        table_categories = re.findall(
            r"^\s*\|\s*\d+\s*\|\s*(.*?)\s*\|$", CONTRIBUTING, re.MULTILINE
        )
        self.assertEqual(table_categories, categories)

    def test_entries_are_alphabetical_within_categories(self):
        _, entries = categories_and_entries(README)
        for category, names in entries.items():
            with self.subTest(category=category):
                self.assertEqual(names, sorted(names, key=str.casefold))

    def test_no_duplicate_entries(self):
        _, entries = categories_and_entries(README)
        names = [name.casefold() for entry_names in entries.values() for name in entry_names]
        self.assertEqual(len(names), len(set(names)), "duplicate app names in README")

        urls = []
        for line in README.splitlines():
            match = ENTRY_LINE.match(line)
            if match:
                urls.append(match.group(2).rstrip("/").casefold())
        self.assertEqual(len(urls), len(set(urls)), "duplicate entry URLs in README")

    def test_entry_format_and_links(self):
        categories, _ = categories_and_entries(README)
        current_category = None
        for line in README.splitlines():
            heading = re.match(r"^## (.+)$", line)
            if heading:
                current_category = heading.group(1)
                continue
            if current_category not in categories or not line.startswith("- "):
                continue
            with self.subTest(line=line[:60]):
                match = ENTRY_LINE.match(line)
                self.assertIsNotNone(match, "entry does not match `- **[Name](url)**: description.`")
                _, url, description = match.groups()
                self.assertTrue(url.startswith("https://"), f"entry URL must use https: {url}")
                host = urlparse(url).hostname or ""
                self.assertFalse(
                    any(host == suffix or host.endswith("." + suffix) for suffix in SHORTENER_HOSTS),
                    f"URL shortener not allowed: {url}",
                )
                param_names = {
                    name.casefold()
                    for name in parse_qs(urlparse(url).query, keep_blank_values=True)
                }
                self.assertFalse(
                    any(
                        name.startswith("utm_") or name in TRACKING_PARAM_NAMES
                        for name in param_names
                    ),
                    f"tracking/affiliate query parameters not allowed: {url}",
                )
                self.assertTrue(description.strip().endswith("."), "description should end with a period")
                self.assertLessEqual(
                    len(description), 300, "description too long; keep it a single concise sentence"
                )


if __name__ == "__main__":
    unittest.main()
