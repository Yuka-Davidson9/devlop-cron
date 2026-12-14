"""Every workflow must call the failure notifier from the esco-duct organization.

The repository moved from daigo-cloud to esco-duct on 2026-12-16. A workflow that
still points at the old owner would rely on GitHub's redirect, so catch it here.

Run: python -m unittest discover -s tests -v
"""
from pathlib import Path
import re
import unittest


WORKFLOWS = Path(__file__).resolve().parents[1] / ".github/workflows"
USES = re.compile(r"uses:\s*([^\s#]+/\.github/actions/notify-failure@\S+)")


class NotifyFailureOwnerTest(unittest.TestCase):
    def test_all_workflows_use_esco_duct(self):
        found = 0
        for path in sorted(WORKFLOWS.glob("*.yml")):
            for ref in USES.findall(path.read_text(encoding="utf-8")):
                found += 1
                with self.subTest(workflow=path.name):
                    self.assertTrue(
                        ref.startswith("esco-duct/devlop-cron/"),
                        f"{path.name}: {ref}",
                    )
        self.assertGreater(found, 0)

    def test_no_old_owner_in_workflows(self):
        for path in sorted(WORKFLOWS.glob("*.yml")):
            with self.subTest(workflow=path.name):
                self.assertNotIn("daigo-cloud", path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
