"""Unit tests for clone-size core logic (offline, no API calls)."""

import unittest

from clone_size.cli import DEMO, render_markdown, render_text
from clone_size.core import (
    RepoData,
    analyze,
    classify_size,
    format_size,
    language_shares,
    parse_repo_ref,
)


class TestParseRepoRef(unittest.TestCase):
    def test_owner_repo(self):
        self.assertEqual(parse_repo_ref("psf/black"), ("psf", "black"))

    def test_full_url(self):
        self.assertEqual(
            parse_repo_ref("https://github.com/psf/black"), ("psf", "black"))

    def test_url_with_git_suffix_and_trailing_slash(self):
        self.assertEqual(
            parse_repo_ref("https://github.com/psf/black.git/"), ("psf", "black"))

    def test_common_pasted_github_references(self):
        refs = [
            "https://github.com/psf/black?tab=readme-ov-file",
            "https://github.com/psf/black#readme",
            "ssh://git@github.com/psf/black.git",
            "git://github.com/psf/black.git",
        ]
        for ref in refs:
            with self.subTest(ref=ref):
                self.assertEqual(parse_repo_ref(ref), ("psf", "black"))

    def test_ssh_style(self):
        self.assertEqual(
            parse_repo_ref("git@github.com:psf/black.git"), ("psf", "black"))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            parse_repo_ref("not-a-repo")
        with self.assertRaises(ValueError):
            parse_repo_ref("")


class TestClassifySize(unittest.TestCase):
    def test_tiers(self):
        self.assertEqual(classify_size(0), "tiny")
        self.assertEqual(classify_size(1023), "tiny")          # <1 MB
        self.assertEqual(classify_size(1024), "small")         # 1 MB
        self.assertEqual(classify_size(10 * 1024 - 1), "small")
        self.assertEqual(classify_size(10 * 1024), "medium")   # 10 MB
        self.assertEqual(classify_size(100 * 1024), "large")   # 100 MB
        self.assertEqual(classify_size(500 * 1024 - 1), "large")
        self.assertEqual(classify_size(500 * 1024), "huge")    # 500 MB

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            classify_size(-1)


class TestFormatSize(unittest.TestCase):
    def test_units(self):
        self.assertEqual(format_size(512), "512 KB")
        self.assertEqual(format_size(8432), "8.2 MB")
        self.assertEqual(format_size(250 * 1024), "250 MB")
        self.assertEqual(format_size(2 * 1024 * 1024), "2.00 GB")


class TestLanguageShares(unittest.TestCase):
    def test_percentages_sorted(self):
        shares = language_shares({"Python": 750, "HTML": 250})
        self.assertEqual(shares[0]["name"], "Python")
        self.assertEqual(shares[0]["percent"], 75.0)
        self.assertEqual(shares[1]["percent"], 25.0)

    def test_empty(self):
        self.assertEqual(language_shares({}), [])
        self.assertEqual(language_shares({"Python": 0}), [])


class TestAnalyzeAndRender(unittest.TestCase):
    def test_analyze_demo(self):
        report = analyze(DEMO)
        self.assertEqual(report.tier, "small")
        self.assertEqual(report.size_human, "8.2 MB")
        self.assertIn("--depth 1", report.shallow_clone)
        self.assertEqual(report.languages[0]["name"], "Python")
        data = report.to_dict()
        self.assertEqual(data["size_kb"], 8432)
        self.assertIn("approximate", data["size_note"])

    def test_render_zh_text(self):
        text = render_text(analyze(DEMO), "zh")
        self.assertIn("大小", text)
        self.assertIn("语言占比", text)
        self.assertIn("浅克隆", text)
        self.assertIn("近似值", text)

    def test_render_en_markdown(self):
        md = render_markdown(analyze(RepoData(
            full_name="a/b", size_kb=600 * 1024, stars=1,
            languages={"Go": 100})), "en")
        self.assertIn("# a/b", md)
        self.assertIn("huge", md)
        self.assertIn("git clone --depth 1", md)


if __name__ == "__main__":
    unittest.main()
