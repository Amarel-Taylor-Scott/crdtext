"""Documentation, skill metadata, and analog 0-100 terminology tests."""

import pathlib
import re
import unittest


class TestDocsAndAnalogHygiene(unittest.TestCase):
    def test_required_docs_and_ecosystem_links(self):
        root = pathlib.Path(__file__).resolve().parent.parent
        for name in ("README.md", "SKILL.md", "llms.txt", "ATTRIBUTION_AND_PRIOR_ART.md", "LICENSE"):
            self.assertTrue((root / name).is_file(), f"Missing {name}")

        readme = (root / "README.md").read_text(encoding="utf-8")
        self.assertIn("## Multi-Silo Analog 0-100 Org Brain Pipeline & Ecosystem", readme)
        self.assertIn("0-100 Analog Confidence & Contention Grader", readme)
        self.assertIn("70%", readme)
        for url in (
            "https://github.com/Amarel-Taylor-Scott/org-brain-generator",
            "https://amarel-taylor-scott.github.io/playgrounds/github-portfolio-org-brain/",
            "https://teleionlabs.com/examples/github-org-brain",
            "https://teleionlabs.com/grader",
            "https://teleionlabs.com/pricing",
        ):
            self.assertIn(url, readme)

        skill = (root / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith("---\nname: crdtext\ndescription: "))
        self.assertIn("70%", skill)

        llms = (root / "llms.txt").read_text(encoding="utf-8")
        for rel_link in (
            "[README.md](README.md)",
            "[SKILL.md](SKILL.md)",
            "[ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md)",
            "[LICENSE](LICENSE)",
        ):
            self.assertIn(rel_link, llms)
        self.assertNotIn("blob/main", llms)
        self.assertNotIn("raw.githubusercontent.com", llms)

    def test_zero_em_dashes_and_analog_terminology_in_docs(self):
        root = pathlib.Path(__file__).resolve().parent.parent
        pattern = re.compile(
            bytes.fromhex(
                "2872756c65626f6f6b7c72756c65626f6f747c72756c655c732b7061636b7c617070726f7665645c732b283f3a6974656d7c72756c657c7265636f72647c636f6e74726f6c7c706f6c6963797c706f6c69636965737c736f757263657c616e737765727c66656564297c6163746976655c732b76657269666965645c732b72756c65737c736869656c647c6c6f74736f66636f6d70616e6965737c6c7578655c732b70726f6d7074696e677c6f66776a6f62737c6265656869697629"
            ).decode("utf-8"),
            re.IGNORECASE,
        )
        for name in ("README.md", "SKILL.md", "llms.txt", "ATTRIBUTION_AND_PRIOR_ART.md"):
            text = (root / name).read_text(encoding="utf-8")
            self.assertNotIn("\u2014", text, f"Em-dash found in {name}")
            self.assertIsNone(pattern.search(text), f"Disallowed binary phrase in {name}")


if __name__ == "__main__":
    unittest.main()
