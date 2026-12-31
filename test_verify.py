from pathlib import Path
import tempfile,unittest
from verify import audit,NEEDED
class GateTests(unittest.TestCase):
    def test_missing(self):
        with tempfile.TemporaryDirectory() as d:self.assertFalse(audit(d)["passed"])
    def test_links(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            for name in NEEDED:(p/name).write_text("Document")
            (p/"skills"/"check").mkdir(parents=True);(p/"skills"/"check"/"SKILL.md").write_text("Guide")
            (p/".github"/"workflows").mkdir(parents=True);(p/".github"/"workflows"/"test.yml").write_text("name: test")
            (p/"app.py").write_text("print(1)")
            self.assertTrue(audit(p)["passed"]);(p/"README.md").write_text("[broken](missing.md)")
            self.assertFalse(audit(p)["passed"])
