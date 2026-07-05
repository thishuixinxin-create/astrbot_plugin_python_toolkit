"""Tool: Run pre-commit checks."""

import subprocess
import sys


def run_precommit(project_dir: str) -> dict:
    """Run pre-commit on all files in the project."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pre_commit", "run", "--all-files"],
            capture_output=True,
            text=True,
            timeout=120,
            cwd=project_dir,
        )
        return {
            "ok": True,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "exit_code": result.returncode,
            "passed": result.returncode == 0,
        }
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "pre-commit timed out (120s)"}
    except FileNotFoundError:
        return {"ok": False, "error": "pre-commit not installed. Run: pip install pre-commit"}
    except Exception as e:
        return {"ok": False, "error": str(e)}
