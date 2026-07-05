"""Tool: Run pytest with coverage."""

import subprocess
import sys


def test_with_coverage(project_dir: str, test_path: str = "") -> dict:
    """Run pytest with coverage and return the report."""
    try:
        cmd = [sys.executable, "-m", "pytest", "--cov", "--cov-report=term-missing"]
        if test_path:
            cmd.append(test_path)
        else:
            cmd.append(project_dir)

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=120,
            cwd=project_dir,
        )
        return {
            "ok": result.returncode in (0, 1),
            "stdout": result.stdout,
            "stderr": result.stderr,
            "exit_code": result.returncode,
            "tests_passed": result.returncode == 0,
        }
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "pytest timed out (120s)"}
    except FileNotFoundError:
        return {"ok": False, "error": "pytest or pytest-cov not installed. Run: pip install pytest pytest-cov"}
    except Exception as e:
        return {"ok": False, "error": str(e)}
