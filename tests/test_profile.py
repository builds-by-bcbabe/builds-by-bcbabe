"""Run: python3 -I tests/test_profile.py  (from the repo root)."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").exists() else ""
TEXT_FILES = [p for p in ROOT.rglob("*") if p.is_file() and p.suffix in {".md", ".py", ".txt"} and ".git" not in p.parts]


class Profile(unittest.TestCase):
    def test_readme_exists(self):
        self.assertGreater(len(README.strip()), 200)

    def test_required_sections(self):
        for h in ("## Projects", "## How I build", "## Next"):
            self.assertIn(h, README)

    def test_relative_links_resolve(self):
        for p in TEXT_FILES:
            for target in re.findall(r"\]\(([^)\s]+)\)", p.read_text(encoding="utf-8")):
                if re.match(r"[a-z]+://|#|mailto:", target):
                    continue
                self.assertTrue((p.parent / target.split("#")[0]).exists(), f"{p.name}: {target}")

    def test_no_emails_phones_or_home_paths(self):
        email = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
        phone = re.compile(r"(?<!\d)(?:\+?1[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?!\d)")
        home = re.compile(r"/(?:Users|home)/[A-Za-z0-9_.-]+")
        for p in TEXT_FILES:
            t = p.read_text(encoding="utf-8")
            for name, rx in (("email", email), ("phone", phone), ("home path", home)):
                self.assertIsNone(rx.search(t), f"{p.relative_to(ROOT)}: {name}")

    def test_no_placeholders(self):
        marker = re.compile(r"\b(TODO|TBD|FIXME)\b|\[NEEDS")
        for p in TEXT_FILES:
            if p.name == "test_profile.py":
                continue
            self.assertIsNone(marker.search(p.read_text(encoding="utf-8")), p.name)

    def test_readme_is_short(self):
        self.assertLess(len(README.splitlines()), 60)


if __name__ == "__main__":
    unittest.main(verbosity=2)
