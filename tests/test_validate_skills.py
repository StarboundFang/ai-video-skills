import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import validate_skills as vs


def make_repo(tmp: Path, skill_body: str, readme_extra: str = "") -> Path:
    (tmp / "skills" / "demo-skill").mkdir(parents=True)
    (tmp / "skills" / "demo-skill" / "SKILL.md").write_text(skill_body, encoding="utf-8")
    (tmp / "README.md").write_text(
        "# repo\n\n| [demo-skill](skills/demo-skill/SKILL.md) | demo |\n" + readme_extra,
        encoding="utf-8",
    )
    return tmp


GOOD = "# Demo Skill\n\n" + ("Real method content. " * 30)


class ValidateSkillsTest(unittest.TestCase):
    def test_good_repo_passes(self):
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), GOOD)
            self.assertEqual(vs.validate(root), [])

    def test_missing_skill_md_fails(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "skills" / "empty-skill").mkdir(parents=True)
            (root / "README.md").write_text("# repo\n", encoding="utf-8")
            problems = vs.validate(root)
            self.assertTrue(any("missing SKILL.md" in p for p in problems))

    def test_unindexed_skill_fails(self):
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), GOOD)
            (root / "README.md").write_text("# repo, no table\n", encoding="utf-8")
            problems = vs.validate(root)
            self.assertTrue(any("not indexed" in p for p in problems))

    def test_private_path_and_todo_fail(self):
        with tempfile.TemporaryDirectory() as d:
            bad = "# Demo\n\nSee /home/someone/project and TODO finish this. " + "x" * 250
            root = make_repo(Path(d), bad)
            problems = vs.validate(root)
            self.assertTrue(any("home path" in p for p in problems))
            self.assertTrue(any("placeholder" in p for p in problems))

    def test_readme_indexing_ghost_skill_fails(self):
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), GOOD, readme_extra="| [ghost](skills/ghost/SKILL.md) |\n")
            problems = vs.validate(root)
            self.assertTrue(any("missing skill: ghost" in p for p in problems))

    def test_real_repo_is_clean(self):
        root = Path(__file__).resolve().parent.parent
        self.assertEqual(vs.validate(root), [])


if __name__ == "__main__":
    unittest.main()
