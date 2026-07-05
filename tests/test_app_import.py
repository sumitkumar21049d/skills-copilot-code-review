import os
import subprocess
import sys
import unittest
from pathlib import Path


class AppImportTest(unittest.TestCase):
    def test_app_can_run_as_a_script(self) -> None:
        repo_root = Path(__file__).resolve().parents[1]
        env = os.environ.copy()
        env["PYTHONPATH"] = str(repo_root / "src") + os.pathsep + env.get("PYTHONPATH", "")
        env["SKIP_DB_INIT"] = "1"

        result = subprocess.run(
            [sys.executable, str(repo_root / "src" / "app.py")],
            cwd=repo_root,
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr or result.stdout)

    def test_app_starts_without_mongodb(self) -> None:
        repo_root = Path(__file__).resolve().parents[1]
        env = os.environ.copy()
        env["PYTHONPATH"] = str(repo_root / "src") + os.pathsep + env.get("PYTHONPATH", "")
        env.pop("SKIP_DB_INIT", None)

        result = subprocess.run(
            [sys.executable, str(repo_root / "src" / "app.py")],
            cwd=repo_root,
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr or result.stdout)


if __name__ == "__main__":
    unittest.main()
