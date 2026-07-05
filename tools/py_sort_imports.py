"""Tool: Sort Python imports with isort."""

import subprocess
import sys


def py_sort_imports(filepath: str) -> dict:
    """Sort imports in a Python file with isort."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "isort", filepath],
            capture_output=True,
            text=True,
            timeout=30,
        )
        return {
            "ok": True,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "exit_code": result.returncode,
        }
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "isort timed out (30s)"}
    except FileNotFoundError:
        return {"ok": False, "error": "isort not installed. Run: pip install isort"}
    except Exception as e:
        return {"ok": False, "error": str(e)}
